import subprocess
import sys

def install(package):
    subprocess.check_call([sys.executeable, "-m", "pip", "install", package])