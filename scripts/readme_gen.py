import subprocess
import json
import sqlite3
from datetime import datetime

DB = "/home/pc2/minecraft-server/logs/players.db"

def get_stats():
    result = subprocess.run(
        ["docker", "stats", "minecraft-server", "--no-stream", "--format", "{{json .}}"],
        capture_output=True, text=True
    )
    return json.loads(result.stdout)

def get_player_count():
    conn = sqlite3.connect(DB)
    cursor = conn.execute("SELECT COUNT(DISTINCT player) FROM events")
    count = cursor.fetchone()[0]
    conn.close()
    return count

def generate_readme():
    stats = get_stats()
    players = get_player_count()
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    readme = f"""# Minecraft Server — Auto Monitor

## Live Stats
| Metric | Value |
|--------|-------|
| CPU Usage | {stats['CPUPerc']} |
| RAM Usage | {stats['MemUsage']} |
| RAM Percent | {stats['MemPerc']} |
| Unique Players | {players} |
| Last Updated | {now} |

## Stack
- Docker + Paper {stats.get('Name', 'minecraft-server')}
- Python automation scripts
- Gmail SMTP alerts
- SQLite player tracking
- Cron scheduled backups

## Scripts
| Script | Purpose |
|--------|---------|
| deploy.py | Deploy and verify server |
| watchdog.py | Auto-restart on crash |
| backup.py | Scheduled world backup |
| monitor.py | Player join/leave tracking |
| stats.py | Daily email digest |
| readme_gen.py | Auto-update this README |
"""

    with open("/home/pc2/minecraft-server/README.md", "w") as f:
        f.write(readme)
    print("README updated!")

if __name__ == "__main__":
    generate_readme()

