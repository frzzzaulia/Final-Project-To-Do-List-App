

# inisilasiasi
try:
    import os
    import subprocess
    import sys
    from pathlib import Path
    import time
    from dotenv import load_dotenv
except ImportError:
    subprocess.check_call([
        sys.executable,"-m","pip","install","--break-system-packages","python-dotenv"
    ])
    from dotenv import load_dotenv

env_path = Path(".env")
if not env_path.exists():
    with open(env_path,"w") as file:
        file.write("INSTALLED_TK = False\n")

    load_dotenv()
    installed = os.getenv("INSTALLED_TK","False") == "True"

try:
    import tkinter as tk
    from tkinter import messagebox
    tkinter_available = True
except ImportError:
    tkinter_available = False


if not installed or not tkinter_available:
    print("Tkinter tidak ditemukan, Mencoba instalasi.....")
    try:
        if sys.platform.startswith("Linux"):
            subprocess.check_call(["sudo","apt-get","install","-y","python3-tk"])