"""Exact evidence for L3917-L3919 and the scoped alternative consumers.

Default and --quick have identical coverage, expected within one minute
and 2 GiB. Integer/Fraction arithmetic, tools.Checker and retained literal
words only. The finite all-cut schedule comparison imports the adjacent
changing_heads checker; no private files or external data are needed.
Finite tests exercise the constructions and controls, not H1 admission.
"""

from tools import evidence_parser
from util.boundary import (
    CHECKER,
    shadow_test,
    schedule_test,
    controls_test,
    fresh_test,
    completion_test,
)
from util.compiler import (
    sharp_shadow,
    two_window_family,
    compiler_test,
    mixed_test,
    native_controls,
)


def main():
    evidence_parser(__doc__).parse_args()
    for leg in (
        shadow_test,
        sharp_shadow,
        fresh_test,
        two_window_family,
        compiler_test,
        mixed_test,
        native_controls,
        schedule_test,
        controls_test,
        completion_test,
    ):
        leg()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
