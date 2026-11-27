"""Exact checks for bounded counters, literal spine paths and core contours.

Default and --quick both check: the whole finite residual lattices for
(q,M)=(3,1),(3,2),(3,4),(5,2); exact height and actual-pair identities;
all local spine identities for 1<=n<2000; finite depth-cap domains K through
1000 as listed in util/graph.py; seven retained optimal paths and their whole
strict sublevel closures; four partial inverse witnesses; both N7 guarded
words on s=0,1,2,3,7,100; symbolic contour fixtures N=23,25,101; native
signed and quinary controls. Integer/Fraction arithmetic, standard library
and tools only. No cached success or private path is read. Normally under
30 seconds and 1 GiB. Quantified conclusions rest on the proof pages.
Run from repository root: uv run --no-sync python followed by this path.
"""

from tools import Checker, evidence_parser
from util import counter, graph, witnesses


def main():
    evidence_parser(__doc__ or '').parse_args()
    checker = Checker()
    checks = [
        ('height identities, actual coupled pairs and native controls', counter.elementary_checks),
        ('finite bounded-counter reset and killing words', counter.check_counters),
        ('literal odd-spine ports and inverse depth bounds', graph.check_local_graph),
        ('paid original paths and complete strict sublevel cuts', witnesses.contour_witnesses),
        ('partial inverse words, original prices and controls', witnesses.partial_witnesses),
        ('N7 full guard, literal binary cylinders and control failures', witnesses.n7_guard),
        ('uniform 23-vertex cut and complete finite-source envelopes', graph.check_uniform_cut),
    ]
    for label,check in checks:
        try:
            check()
        except (ArithmeticError, ValueError, KeyError, IndexError, RuntimeError, OSError) as error:
            checker.check(label,False,str(error))
        else:
            checker.check(label,True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
