"""Reconstruct direct-congruence candidates into ignored output only."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'util'))
from direct_compare import run_comparisons

if __name__=='__main__':
    run_comparisons()
