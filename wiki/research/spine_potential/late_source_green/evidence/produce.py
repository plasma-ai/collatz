"""Optional bounded inverse search; emitted candidates are not upper bounds.

Run from the repository root with uv run --no-sync python <this file>.
All generated source candidates are forward-replayed. The default main.py
replays the retained witnesses without repeating heuristic discovery.
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))
from inverse_search import run

for target in (13, 20, 40, 2308, 7547108969323217) + tuple(
        (3**j-1)//2 for j in (16,32,64,128,256)):
    run(target)
