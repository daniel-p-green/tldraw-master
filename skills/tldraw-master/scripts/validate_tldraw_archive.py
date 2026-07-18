#!/usr/bin/env python3
"""Read-only structural validator for a closed .tldraw archive."""

from __future__ import annotations

import argparse
import json
import sqlite3
import sys
import tempfile
import zipfile
from collections import Counter
from pathlib import Path, PurePosixPath
from typing import Any

MAX_MEMBER_BYTES = 512 * 1024 * 1024


def issue(level: str, code: str, message: str) -> dict[str, str]:
    return {"level": level, "code": code, "message": message}


def _decode_record(raw: Any) -> dict[str, Any]:
    if isinstance(raw, memoryview):
        raw = raw.tobytes()
    if isinstance(raw, bytes):
        raw = raw.decode("utf-8")
    value = json.loads(raw)
    if not isinstance(value, dict):
        raise ValueError("record is not a JSON object")
    return value


def _unsafe_member(name: str) -> bool:
    path = PurePosixPath(name)
    return path.is_absolute() or ".." in path.parts


def validate(path: Path) -> dict[str, Any]:
    findings: list[dict[str, str]] = []
    summary: dict[str, Any] = {
        "path": str(path),
        "records": 0,
        "shapeTypes": {},
        "pages": 0,
        "assets": 0,
        "hasDocumentScript": False,
    }

    if path.suffix.lower() != ".tldraw":
        findings.append(issue("warning", "extension", "Expected a .tldraw filename."))
    if not path.is_file():
        findings.append(issue("error", "missing-file", "File does not exist."))
        return {"ok": False, "summary": summary, "findings": findings}
    if not zipfile.is_zipfile(path):
        findings.append(issue("error", "not-archive", "File is not a readable ZIP-based archive."))
        return {"ok": False, "summary": summary, "findings": findings}

    try:
        with zipfile.ZipFile(path) as archive:
            infos = archive.infolist()
            names = {entry.filename for entry in infos}
            for entry in infos:
                if _unsafe_member(entry.filename):
                    findings.append(issue("error", "unsafe-path", f"Unsafe archive member: {entry.filename}"))
                if entry.file_size > MAX_MEMBER_BYTES:
                    findings.append(issue("error", "oversize-member", f"Archive member exceeds 512 MiB: {entry.filename}"))

            for required in ("metadata.json", "db.sqlite"):
                if required not in names:
                    findings.append(issue("error", "missing-member", f"Missing required member: {required}"))

            if "metadata.json" in names:
                try:
                    metadata = json.loads(archive.read("metadata.json"))
                    if not isinstance(metadata, dict):
                        raise ValueError("metadata is not an object")
                    summary["formatVersion"] = metadata.get("formatVersion")
                    summary["documentClock"] = metadata.get("documentClock")
                    if metadata.get("formatVersion") is None:
                        findings.append(issue("warning", "metadata-version", "metadata.json has no formatVersion."))
                except (json.JSONDecodeError, UnicodeDecodeError, ValueError) as exc:
                    findings.append(issue("error", "metadata-json", f"Invalid metadata.json: {exc}"))

            summary["assets"] = sum(1 for name in names if name.startswith("assets/") and not name.endswith("/"))
            summary["hasDocumentScript"] = any(
                name.startswith("script/") and not name.endswith("/") for name in names
            )

            if "db.sqlite" in names and not any(f["level"] == "error" for f in findings):
                with tempfile.TemporaryDirectory(prefix="tldraw-validate-") as temp_dir:
                    db_path = Path(temp_dir) / "db.sqlite"
                    db_path.write_bytes(archive.read("db.sqlite"))
                    records: list[dict[str, Any]] = []
                    try:
                        connection = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
                        try:
                            tables = {
                                row[0]
                                for row in connection.execute(
                                    "SELECT name FROM sqlite_master WHERE type = 'table'"
                                )
                            }
                            if "documents" not in tables:
                                findings.append(issue("error", "documents-table", "db.sqlite has no documents table."))
                            else:
                                for record_id, raw_state in connection.execute("SELECT id, state FROM documents"):
                                    try:
                                        record = _decode_record(raw_state)
                                        if record.get("id") != record_id:
                                            findings.append(
                                                issue(
                                                    "warning",
                                                    "record-id",
                                                    f"Row id and record id differ: {record_id}",
                                                )
                                            )
                                        records.append(record)
                                    except (json.JSONDecodeError, UnicodeDecodeError, ValueError, TypeError) as exc:
                                        findings.append(issue("error", "record-json", f"Invalid record {record_id}: {exc}"))
                        finally:
                            connection.close()
                    except sqlite3.Error as exc:
                        findings.append(issue("error", "sqlite", f"Cannot read db.sqlite: {exc}"))

                    summary["records"] = len(records)
                    type_names = Counter(record.get("typeName", "unknown") for record in records)
                    shape_types = Counter(
                        record.get("type", "unknown")
                        for record in records
                        if record.get("typeName") == "shape"
                    )
                    summary["recordTypes"] = dict(sorted(type_names.items()))
                    summary["shapeTypes"] = dict(sorted(shape_types.items()))
                    summary["pages"] = type_names.get("page", 0)

                    ids = [record.get("id") for record in records if isinstance(record.get("id"), str)]
                    if len(ids) != len(set(ids)):
                        findings.append(issue("error", "duplicate-id", "Document contains duplicate record ids."))
                    if not type_names.get("document"):
                        findings.append(issue("error", "document-record", "No document record found."))
                    if not type_names.get("page"):
                        findings.append(issue("error", "page-record", "No page record found."))
    except (OSError, zipfile.BadZipFile, RuntimeError) as exc:
        findings.append(issue("error", "archive-read", f"Cannot inspect archive: {exc}"))

    ok = not any(finding["level"] == "error" for finding in findings)
    return {"ok": ok, "summary": summary, "findings": findings}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--json", action="store_true", dest="as_json")
    args = parser.parse_args(argv)

    result = validate(args.archive.resolve())
    if args.as_json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        status = "OK" if result["ok"] else "INVALID"
        summary = result["summary"]
        print(f"{status}: {summary['path']}")
        print(
            f"records={summary['records']} pages={summary['pages']} "
            f"assets={summary['assets']} script={summary['hasDocumentScript']}"
        )
        if summary.get("shapeTypes"):
            rendered_types = ", ".join(
                f"{name}={count}" for name, count in summary["shapeTypes"].items()
            )
            print(f"shapes: {rendered_types}")
        for finding in result["findings"]:
            print(f"{finding['level'].upper()} {finding['code']}: {finding['message']}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())

