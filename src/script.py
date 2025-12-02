import requests
import subprocess

print("Python script executed successfully")
print(f"Requests version: {requests.__version__}")

node_version = subprocess.check_output(['node', '--version']).decode().strip()
print(f"Node version: {node_version}")