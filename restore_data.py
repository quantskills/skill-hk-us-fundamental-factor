"""Restore the bundled data without overwriting locally changed research files."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PARTS = ROOT / "data-parts"


def verify(data, entry):
    if len(data) != entry["size"] or hashlib.sha256(data).hexdigest() != entry["sha256"]:
        raise ValueError(f"Checksum or length mismatch for {entry['file']}")


def main():
    manifest = json.loads((PARTS / "manifest.json").read_text(encoding="utf-8"))
    for item in manifest:
        path = (ROOT / item["file"]).resolve()
        if not path.is_relative_to(ROOT) or path.is_relative_to(PARTS):
            raise ValueError("Unexpected restore path")
        if path.exists():
            verify(path.read_bytes(), item)
            continue
        data = bytearray()
        for part in item["parts"]:
            src = (PARTS / part["file"]).resolve()
            if src.parent != PARTS:
                raise ValueError("Unexpected part path")
            content = src.read_bytes()
            verify(content, part)
            data.extend(content)
        verify(data, item)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as f:
            f.write(data)
        verify(path.read_bytes(), item)
        print(f"Restored {item['file']}")


if __name__ == "__main__":
    main()
