"""Replay dense-pole closure, periodic envelopes, normalization, and controls."""
from contextlib import redirect_stdout
from tools import evidence_parser
from util import certificate, normalization
from util.arithmetic import CHECKER, OUT

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT/'replay.txt').open('w') as log, redirect_stdout(log):
        certificate.main()
        normalization.main()
    return CHECKER.finish()

if __name__ == '__main__':
    raise SystemExit(main())
