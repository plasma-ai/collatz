"""Replay exact pole shadows, paid resonances and reset-budget first tests."""

from contextlib import redirect_stdout
from tools import evidence_parser
from util.arithmetic import CHECKER, OUT
from util import (
    shadow_test,
    resonant_returns,
    three_zero_returns,
    zero_resets,
    resonant_certificate,
    same_pair,
    resonance_failure,
    nested_resonance,
    zero_budget,
    word_certificates,
)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "replay.txt").open("w") as log, redirect_stdout(log):
        for module in (
            word_certificates,
            shadow_test,
            resonant_returns,
            three_zero_returns,
            zero_resets,
            resonant_certificate,
            same_pair,
            resonance_failure,
            nested_resonance,
            zero_budget,
        ):
            module.main()
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
