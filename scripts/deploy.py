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

def deploy():
    print("Starting Minecraft server...")
    subprocess.run(["docker", "compose", "up", "-d"], cwd="/home/pc2/minecraft-server")

    print("Waiting for server to start...")
    for i in range(24):
        if check_port():
            print("Server is UP on port 25565")
            send_email("Minecraft Started", "Server is up and running on port 25565")
            return
        time.sleep(5)

    print("Server did not start in time!")
    send_email("Minecraft FAILED", "Server did not start within 2 minutes")

if __name__ == "__main__":
    deploy()
