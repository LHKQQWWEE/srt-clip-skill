#!/usr/bin/env python3
"""Development-only exact mirror sync for the canonical C2 Skill tree."""

from __future__ import annotations

import os
import shutil
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = SKILL_ROOT.parents[1]
CANONICAL = SKILL_ROOT
MIRROR = REPO_ROOT / ".agents" / "skills" / SKILL_ROOT.name
IGNORE = shutil.ignore_patterns("__pycache__", "*.py[cod]", ".pytest_cache")


def sync_mirror(source: Path = CANONICAL, destination: Path = MIRROR) -> int:
    source = Path(source).resolve()
    destination = Path(destination).resolve()
    if not source.is_dir() or source == destination or source in destination.parents:
        raise ValueError("source and mirror paths are invalid")
    package_root = source.parents[1]
    mirror_root = destination.parents[1]
    package_metadata = (
        (package_root / "plugin.json", mirror_root / "plugin.json"),
        (package_root / ".codex-plugin" / "plugin.json", mirror_root / ".codex-plugin" / "plugin.json"),
    )
    for source_file, _ in package_metadata:
        if not source_file.is_file():
            raise FileNotFoundError(f"hash-referenced package metadata is missing: {source_file}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_name(f".{destination.name}.sync-tmp")
    backup = destination.with_name(f".{destination.name}.sync-backup")
    for path in (temporary, backup):
        if path.exists():
            shutil.rmtree(path)
    shutil.copytree(source, temporary, ignore=IGNORE)
    if destination.exists():
        os.replace(destination, backup)
    try:
        os.replace(temporary, destination)
    except Exception:
        if backup.exists() and not destination.exists():
            os.replace(backup, destination)
        raise
    if backup.exists():
        shutil.rmtree(backup)
    for source_file, mirror_file in package_metadata:
        mirror_file.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_file, mirror_file)
    return sum(path.is_file() for path in destination.rglob("*")) + len(package_metadata)


if __name__ == "__main__":
    count = sync_mirror()
    print(f"synced {count} files: {CANONICAL} -> {MIRROR}")

