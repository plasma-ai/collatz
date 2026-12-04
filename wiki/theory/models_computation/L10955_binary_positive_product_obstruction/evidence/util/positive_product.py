"""Replay the shared exact periodic and positive-tail constructions."""
from pathlib import Path
import runpy

def main():
    model = Path(__file__).resolve().parents[3]
    runpy.run_path(str(model / 'L10954_payer_periodic_growth/evidence/util/periodic_lift.py'), run_name='__main__')

if __name__ == '__main__':
    main()
