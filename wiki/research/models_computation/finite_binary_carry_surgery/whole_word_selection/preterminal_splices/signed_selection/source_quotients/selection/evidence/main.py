"""Exact evidence for source winding selection and its counting limits.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/evidence/main.py

The default checks the complete counting range through p=5000 and exact tail
inequalities; all minima through 391; top-type full fibers through p=24 and
every D>0,p<2k type through p=20; fixed-modulus recurrences; ten declared
rotation/power controls; complete carry graphs for two stated sources; literal
distributed placements, canonical prefix costs, all-r control inputs, and
exact unit-prefix counterexamples. Dependencies: standard library, numpy,
sympy, tools.Checker. Arithmetic is integer/rational; numpy int64 is used only
for words of length at most 24, within its exact range. Expected runtime is
about a minute. No quick mode, network, cached result or private input is used.
This is author evidence, not independent verification or a unit selector.
"""
from contextlib import redirect_stdout
from io import StringIO
from util import carries, core, counting, coupling, graph, prefixes, rotation_carries
from util import insertion_checks, mixed_certificates, cofactor_tests
from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    checks = (
        ('signed block identity, source-arc graphs and automatic minimum window', insertion_checks.main),
        ('mixed J/K graphs, full divisors and complete canonical costs', mixed_certificates.main),
        ('cofactor failures, periodic embedding rank and primitive collision', cofactor_tests.main),
        ('exact counting range, tail interfaces and small minima', counting.room),
        ('offset-235 full insertion range and rational controls', counting.insertion),
        ('complete top-type fibers and prescribed-zero counterexamples', counting.fibers),
        ('all declared nonterminal-shape types and fixed-modulus recursion', rotation_carries.rotation_test),
        ('distributed full-word carry witness with canonical costs', rotation_carries.carry_test),
        ('local valuation compiler and scoped greedy failure', carries.main),
        ('complete source-winding graphs and cycle/rank certificates', graph.main),
        ('coupled prefixes, primitive powers and all native map controls', coupling.main),
        ('unit-prefix order and nonexpansion counterexamples', prefixes.run),
        ('original all-r exclusions and ordinary terminal seed cost', core.foundations),
    )
    for label, check in checks:
        try:
            with redirect_stdout(StringIO()):
                check()
        except Exception as exc:
            checker.check(f'{label}: {exc}', False)
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
