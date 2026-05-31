import subprocess
import json
import sys
sys.path.insert(0, "/home/pc2/minecraft-server/scripts")
from mailer import send_email

def get_stats():
    result = subprocess.run(
        ["docker", "stats", "minecraft-server", "--no-stream", "--format", "{{json .}}"],
        capture_output=True, text=True
    )
    data = json.loads(result.stdout)
    return data

def daily_report():
    stats = get_stats()
    body = f"""
Minecraft Server Daily Report
==============================
CPU Usage:    {stats['CPUPerc']}
RAM Usage:    {stats['MemUsage']}
RAM Percent:  {stats['MemPerc']}
Network I/O:  {stats['NetIO']}
Block I/O:    {stats['BlockIO']}
"""
    print(body)
    send_email("Minecraft Daily Stats", body)

if __name__ == "__main__":
    daily_report()
