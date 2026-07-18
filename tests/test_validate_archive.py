from __future__ import annotations

import importlib.util
import json
import sqlite3
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "tldraw-master" / "scripts" / "validate_tldraw_archive.py"
SPEC = importlib.util.spec_from_file_location("validate_tldraw_archive", SCRIPT)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class ArchiveValidatorTest(unittest.TestCase):
    def make_archive(self, root: Path, *, include_page: bool = True) -> Path:
        database = root / "db.sqlite"
        connection = sqlite3.connect(database)
        connection.execute("CREATE TABLE documents (id TEXT PRIMARY KEY, state BLOB)")
        records = [
            {"id": "document:document", "typeName": "document", "name": "Test"},
        ]
        if include_page:
            records.append({"id": "page:page", "typeName": "page", "name": "Page"})
        records.append(
            {
                "id": "shape:box",
                "typeName": "shape",
                "type": "geo",
                "parentId": "page:page",
                "props": {"w": 200, "h": 100},
            }
        )
        for record in records:
            connection.execute(
                "INSERT INTO documents (id, state) VALUES (?, ?)",
                (record["id"], json.dumps(record).encode("utf-8")),
            )
        connection.commit()
        connection.close()

        archive_path = root / "sample.tldraw"
        with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_STORED) as archive:
            archive.writestr("metadata.json", json.dumps({"formatVersion": 1, "documentClock": 2}))
            archive.write(database, "db.sqlite")
        return archive_path

    def test_valid_archive(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            result = MODULE.validate(self.make_archive(Path(temp)))
            self.assertTrue(result["ok"])
            self.assertEqual(result["summary"]["shapeTypes"], {"geo": 1})
            self.assertEqual(result["summary"]["pages"], 1)

    def test_missing_page_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            result = MODULE.validate(self.make_archive(Path(temp), include_page=False))
            self.assertFalse(result["ok"])
            self.assertIn("page-record", {finding["code"] for finding in result["findings"]})


if __name__ == "__main__":
    unittest.main()

