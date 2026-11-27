"""Optional finite search; neither timeout nor uncertified UNSAT is proof.

Run from the repository with --large --taper for the unresolved 68/43
instance. SAT witnesses are replayed by exact ordinary integer arithmetic.
This search needs the repository's z3-solver dependency. It writes only stdout.
"""

import argparse
from util import code_search


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--large", action="store_true")
    parser.add_argument("--taper", action="store_true")
    parser.add_argument("--timeout", type=int, default=20000)
    args = parser.parse_args()
    method = code_search.tapered_search if args.taper else code_search.search
    method(68 if args.large else 19, 43 if args.large else 12, args.timeout)


if __name__ == "__main__":
    main()
