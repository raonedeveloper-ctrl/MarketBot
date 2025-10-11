import os
import tarfile
import time
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
BACK = BASE / "backups"
BACK.mkdir(exist_ok=True)

timestamp = time.strftime("%Y%m%d-%H%M%S")
targets = [
    DATA / "database.db",
    DATA / "users.json",
    DATA / "products.json",
    DATA / "stats.json",
]

with tarfile.open(BACK / f"backup-{timestamp}.tar.gz", "w:gz") as archive:
    for path in targets:
        if path.exists():
            archive.add(path, arcname=path.name)

print("OK")
