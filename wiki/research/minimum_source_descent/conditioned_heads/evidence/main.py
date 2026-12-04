"""Evidence for L12178--L12180 and the conditioned-head research tests.

From the repository root:
uv run --no-sync python -O wiki/research/minimum_source_descent/conditioned_heads/evidence/main.py

Checks exact reservoir identities, original prices and complete ordinary
histories; endpoint-flow kernels through six forced trits; the finite
constant-A fiber sum and its exact analytic tail bound; the K27 transition
table and loop; native controls; and the declared finite compiler tests.
Arithmetic is integer/Fraction, with gmpy2 integers for long source words.
Inputs: local mathematical words/dead-word assets and stated fixed seeds.
Dependencies: repository tools and gmpy2. No scratch files or network.
Full mode takes a few minutes; --quick omits the three finite compiler
censuses. Every theorem check remains active under Python -O.
The all-order reductions are on the claim/research pages. Finite tests
prove neither infinite coverage nor E_min9, H1 DOMAIN or residual measure.
"""
from contextlib import redirect_stdout
import io
import sys
import time

from tools import Checker, evidence_parser
from util import checks, compiler_checks, controls, fiber, finite_models
from util import k27, kernel_checks, reservoir, unbounded, words


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    legs = [('switched reservoir and divergent raw-mean lower bound', reservoir.main),
            ('exact endpoint identity, kernel levels and rational potential control', kernel_checks.main),
            ('constant-A native fiber with rigorous endpoint tail', fiber.main),
            ('K27 native transition table and unbounded run loop', k27.main),
            ('native three-minus and five-plus cycles', controls.main),
            ('ties, H1 histories, B reservoir and first-crossing controls', checks.main)]
    if args.quick:
        print('Reduced coverage: finite graph, unbounded-offset and reservoir censuses omitted.')
    else:
        legs += [('mixed-clock and odd-denominator dead-word coverage', finite_models.main),
                 ('unbounded-offset finite donor pools', unbounded.main),
                 ('complete finite reservoir compiler and native replays', compiler_checks.main)]
    for name, run in legs:
        start = time.monotonic()
        capture = io.StringIO()
        try:
            with redirect_stdout(capture):
                run()
        except Exception as exc:
            checker.check(name, False, f'{type(exc).__name__}: {exc}')
            print(capture.getvalue()[-2000:])
        else:
            checker.check(name, True)
        print(f'    elapsed {time.monotonic()-start:.2f}s', flush=True)
    try:
        words.follow(2, '1')
    except ValueError:
        rejected = True
    else:
        rejected = False
    checker.check('incorrect parity fails even under optimization', rejected)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
