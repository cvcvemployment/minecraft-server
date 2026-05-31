import subprocess
import os
import time
import sys
from datetime import datetime
sys.path.insert(0, "/home/pc2/minecraft-server/scripts")
from mailer import send_email

BACKUP_DIR = "/home/pc2/minecraft-server/backups"
WORLD_DIR = "/home/pc2/minecraft-server/data/world"

def backup():
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
    filename = f"{BACKUP_DIR}/world_{timestamp}.tar.gz"

    print(f"Creating backup: {filename}")
    result = subprocess.run(
        ["tar", "-czf", filename, WORLD_DIR],
        capture_output=True
    )

    if result.returncode == 0:
        size = os.path.getsize(filename)
        size_mb = round(size / 1024 / 1024, 2)
        print(f"Backup done: {size_mb} MB")
        send_email("Minecraft Backup Done", f"Backup saved: {filename}\nSize: {size_mb} MB")
    else:
        send_email("Minecraft Backup FAILED", result.stderr.decode())

if __name__ == "__main__":
    backup()
