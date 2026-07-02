#!/usr/bin/env python3
"""Organizes files in a directory by extension."""

import os
from pathlib import Path

EXTENSION_MAP = {
    '.py': 'python',
    '.js': 'javascript',
    '.ts': 'typescript',
    '.md': 'markdown',
    '.txt': 'text',
    '.jpg': 'images',
    '.png': 'images',
}

def organize(directory: str) -> None:
    path = Path(directory)
    for file in path.iterdir():
        if file.is_file():
            ext = file.suffix.lower()
            if ext in EXTENSION_MAP:
                dest = path / EXTENSION_MAP[ext]
                dest.mkdir(exist_ok=True)
                file.rename(dest / file.name)
                print(f"Moved {file.name} -> {EXTENSION_MAP[ext]}/")
