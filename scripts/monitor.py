import subprocess
import sqlite3
import re
import sys
from datetime import datetime
sys.path.insert(0, "/home/pc2/minecraft-server/scripts")
from mailer import send_email

DB = "/home/pc2/minecraft-server/logs/players.db"

def init_db():
    conn = sqlite3.connect(DB)
    conn.execute("""CREATE TABLE IF NOT EXISTS events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        player TEXT,
        event TEXT
    )""")
    conn.commit()
    return conn

def parse_line(line, conn):
    join = re.search(r'\[.*\]: (\w+) joined the game', line)
    leave = re.search(r'\[.*\]: (\w+) left the game', line)

    if join:
        player = join.group(1)
        print(f"JOIN: {player}")
        conn.execute("INSERT INTO events VALUES (NULL,?,?,?)",
                    (datetime.now().isoformat(), player, "join"))
        conn.commit()
        send_email("Player Joined", f"{player} joined the server")

    if leave:
        player = leave.group(1)
        print(f"LEAVE: {player}")
        conn.execute("INSERT INTO events VALUES (NULL,?,?,?)",
                    (datetime.now().isoformat(), player, "leave"))
        conn.commit()

def monitor():
    conn = init_db()
    print("Monitor started...")
    process = subprocess.Popen(
        ["docker", "logs", "-f", "minecraft-server"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT
    )
    for line in iter(process.stdout.readline, b''):
        parse_line(line.decode(), conn)

if __name__ == "__main__":
    monitor()
