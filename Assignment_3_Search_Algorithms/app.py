from pathlib import Path
import subprocess
import sys

if __name__ == "__main__":
    for script in ("dijkstra.py", "ugv_path_planning.py"):
        subprocess.run([sys.executable, str(Path(__file__).resolve().parent / script)], check=True)
