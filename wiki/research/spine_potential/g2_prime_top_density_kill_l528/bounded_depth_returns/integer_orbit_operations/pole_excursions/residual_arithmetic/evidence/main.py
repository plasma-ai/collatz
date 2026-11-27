"""Replay exact residual guards, even clearing, and a paid expanding return."""
from contextlib import redirect_stdout
from tools import evidence_parser
from util import clearing_checks, negative_tree, original_guards, return_equation
from util.arithmetic import CHECKER, OUT

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT/'replay.txt').open('w') as log, redirect_stdout(log):
        original_guards.main()
        clearing_checks.main()
        negative_tree.main()
        return_equation.main()
    return CHECKER.finish()

if __name__ == '__main__':
    raise SystemExit(main())
