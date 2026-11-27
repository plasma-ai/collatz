"""Optional numerical proposal search; non-discovery is not infeasibility.

Uses the installed numpy/scipy packages. Enumerates the two held source words
and exactly filters raw/composed peaks before proposing fixed-weight supports
with floating linear programming. A proposed positive solution must pass the
Fraction reconstruction in util/coarse_search.py. No result here is needed by
main.py or by the all-length claims. Writes ignored output/ only.
"""
import os
from pathlib import Path
import sys

for variable in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[variable] = "1"
sys.path.insert(0, str(Path(__file__).resolve().parent / "util"))

if __name__ == "__main__":
    import coarse_search
    coarse_search.main()
