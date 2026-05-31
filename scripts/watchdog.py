import subprocess
import socket
import time
import sys
sys.path.insert(0, "/home/pc2/minecraft-server/scripts")
from mailer import send_email

def check_port(host="localhost", port=25565, timeout=5):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False

def restart_server():
    print("Server down! Restarting...")
    subprocess.run(["docker", "restart", "minecraft-server"])
    time.sleep(30)
    if check_port():
        send_email("Minecraft Restarted", "Server crashed and was restarted successfully")
    else:
        send_email("Minecraft CRITICAL", "Server crashed and failed to restart!")

def watch():
    print("Watchdog started...")
    while True:
        if not check_port():
            restart_server()
        time.sleep(30)

if __name__ == "__main__":
    watch()
