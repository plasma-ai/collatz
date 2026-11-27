from pathlib import Path
import sys

P = Path(sys.argv[1]).resolve()
P.mkdir(parents=True, exist_ok=True)
OUTPUT = P
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
