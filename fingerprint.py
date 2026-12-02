import hashlib
from pathlib import Path

IGNORE = {".DS_Store"}   # macOS Finder creates this on its own


def fingerprint(path: Path) -> str:
    """Return the SHA-256 hash of a file's contents."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def snapshot(folder: Path) -> dict[str, str]:
    """Fingerprint every file (any type) in a folder."""
    return {
        p.name: fingerprint(p)
        for p in folder.glob("*")
        if p.is_file() and p.name not in IGNORE
    }


def compare(before: dict, after: dict) -> list[str]:
    """Files that exist in both snapshots but whose content changed."""
    changed = []
    for name, digest in before.items():
        if name in after and after[name] != digest:
            changed.append(name)
    return changed


def files_amount(before: dict, after: dict):
    """Return (deleted_files, new_files)."""
    deleted_files = sorted(before.keys() - after.keys())
    new_files = sorted(after.keys() - before.keys())
    return deleted_files, new_files
