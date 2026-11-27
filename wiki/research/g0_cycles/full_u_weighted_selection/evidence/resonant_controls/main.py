"""Exact finite controls for the resonant selection argument.

From repository root:
uv run --no-sync python -O wiki/research/g0_cycles/full_u_weighted_selection/evidence/resonant_controls/main.py

Inputs: L11060's template certificate and local util/ sources. Python exact
integer/rational arithmetic and a C++17 compiler; about a minute and under
0.2 GiB for the compiled graph. Builds only in ignored output/ or --outdir.
Checks simultaneous ordinary local images, conductor residues, the complete
denominator-251 constant-block graph, scoped finite-state failures, the exact
tail obstruction and finite clock repairs. No ordinary cyclic source census
or universal source obstruction is claimed. --quick runs the same full scope.
"""

import contextlib
import importlib
import io
import random
import shutil
import subprocess
import sys
from collections import deque
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))
from arithmetic import A, B, GSTAR, rho, row  # noqa: E402
from support import CHECKER, need  # noqa: E402


def phase_and_image_controls():
    rng = random.Random(1)
    for _ in range(300):
        ls = [rng.choice([0, 1, 2, 3, 4, 4, 4, 5, 5, 6, 9]) for _ in range(rng.choice([1, 3, 5, 7, 9, 11]))]
        t, T, clock, phi = 21*len(ls)+sum(ls), 0, 0, [0]
        for l in ls:
            T, clock = 3**(21+l)*T+2**(clock+l), clock+36+l
            phi.append(phi[-1]+l-4)
        for p in (11, 13, 191, 36791):
            y = 2*pow(3, -1, p) % p
            expected = pow(3, t-21, p)*pow(y, 4, p)*sum(pow(y, v, p) for v in phi[1:]) % p
            need(T % p == expected, 'twisted phase sum on full signed-excess orders')
    goods = next(s['maximal_good'] for s in row['spectra'] if not s['boxed'])
    images = []
    for p, coefficient in zip((11, 13, 191, 36791), (9714, 16290, 65084, 208059662), strict=True):
        item = next(s for s in goods if s['modulus'] % (GSTAR//p) == 0)
        R = rho(item['word'])+row['c']
        need(gcd(R, GSTAR) == GSTAR//p and R//(GSTAR//p) == coefficient, 'exact primitive prime-image coefficient')
        images.append(R)
    for i, R in enumerate(images):
        for RR in images[:i]:
            need(gcd(R-RR, GSTAR) > 1, 'different prime images cannot be one smooth adjacent transfer')
    divisors = [1]
    for p in (11, 13, 191, 36791):
        divisors += [p*d for d in divisors[:]]
    need(len(divisors) == 16, 'complete divisor domain')
    for d in divisors:
        if d != GSTAR:
            need(any(item['modulus'] % d == 0 and (rho(item['word'])+row['c']) % d == 0 for item in goods), 'proper divisor has an explicit target')
    # This module replays one common ordinary window, not separate sources.
    importlib.import_module('local_images')


def constant_block_graph(outdir):
    low, high = A-2**25, 3**24+2**16*(3**24-2**24)
    need(rho([1]*24+[16]) == low and rho([16]+[1]*24) == high, 'constant-block numerator extrema')
    need(((low+GSTAR-1)//GSTAR, high//GSTAR) == (844, 18418738), 'complete scaled cycle interval')
    need(F(18418738+251)*F(3, 2)**40 < 2**48, 'shortcut intermediate values fit uint64')
    compiler = shutil.which('c++')
    need(compiler is not None, 'C++17 compiler available')
    outdir.mkdir(parents=True, exist_ok=True)
    binary = outdir/'constant_block_graph'
    subprocess.run([compiler, '-std=c++17', '-O3', str(HERE/'util/constant_block_graph.cpp'), '-o', str(binary)], check=True, timeout=60)
    result = subprocess.run([str(binary.resolve())], check=True, text=True, capture_output=True, timeout=120)
    lines = result.stdout.splitlines()
    need('interval 844 18418738; retained edges 211207' in lines, 'complete graph edge count')
    need('all edges agree with exact 40-step shortcut replay' in lines, 'separate shortcut replay on every start')
    cycles = [line.split() for line in lines if line.startswith('cycle ')]
    need(len(cycles) == 1 and cycles[0][:5] == ['cycle', '1', 'length', '2', 'boundaries']
         and sorted(map(int, cycles[0][5:])) == [27781, 29287]
         and 'total cycles 1' in lines, 'sole constant-block cycle and its exact boundaries')
    for q in (5, 7, 17, 19, 23, 29, 31, 37, 41, 43, 47):
        N = 16*pow(251, -1, q) % q
        need((A*N+16*GSTAR)*pow(B, -1, q) % q == N, 'residue fixed class')
    for q in (251, 251**2):
        N, count = 0, 0
        while True:
            N = (A*N+16*GSTAR)*pow(B, -1, q) % q
            count += 1
            if N == 0:
                break
            need(count < q, 'residue orbit closes within declared modulus')
        need(count == q and count % 2 == 1, 'odd prime-power residue period')


def old_state_controls():
    from offsets import transfer
    from clock_graph import anchor, transition
    W = [4, 6, 6, 7, 5]
    expected = {115: (2, 0), 117: (2, 2), 119: (2, 2), 121: (2, 0),
                123: (1, 2), 129: (1, 2), 131: (2, 2), 133: (2, 2), 141: (2, 2)}
    for k, pair in expected.items():
        states = [111-k, 117-k]
        images = []
        for start in states:
            state = start
            for l in W:
                result = transfer(l, k, state)
                if result is None or result[0] not in states:
                    state = None
                    break
                state = result[0]
            images.append(2 if state is None else states.index(state))
        need(tuple(images) == pair and images[0] != 0 and images[1] != 1, 'no periodic old-pair path through W')
    # Close each selected enlarged graph, including dyadic clock redistribution.
    for k in (45, 85, 87, 111, *expected):
        c, offsets = anchor(k)
        todo = deque((c, d) for d in offsets)
        seen, edges = set(todo), {}
        while todo:
            state = todo.popleft()
            edges[state] = {}
            for l in range(4, 8):
                result = transition(l, *state, maxden=6)
                if result is not None:
                    nxt = result[0]
                    edges[state][l] = nxt
                    if nxt not in seen:
                        seen.add(nxt)
                        todo.append(nxt)
            need(len(seen) < 5000, 'finite graph completed without a state cutoff')
        for start in seen:
            state = start
            for l in W:
                state = edges[state].get(l)
                if state is None:
                    break
            need(state != start, 'no returning W path in the complete enlarged graph')


def compressed_control():
    from compressed_order import W, r, residues
    lam, mu = F(1), F(0)
    for l in W:
        slope = F(3**(21+l), 2**(36+l))
        lam, mu = slope*lam, slope*mu+F(GSTAR, 2**36)
    need(lam > 1 and mu/(lam-1) < 1, 'expanding W offset bound')
    need(F(A, B)**8*lam == F(3**333, 2**528) < F(9, 10), 'contracting paired W and four tail')
    need(r > 100 and F(9, 10)**100 < F(1, 10) and F(16, 251) < F(1, 10), 'compressed nonordinary minimum bound')
    need((13*r+2, 333*r+50, 528*r+80, 8*r+2) == (4543567, 116385215, 184538720, 2796042), 'compressed order totals')
    expected = [(11, 77, 2), (13, 130, 5), (191, 19864, 13), (36791, 1174037601, 294)]
    need(residues(2) == expected and all(d % p == 0 and d != 0 and t != 0 for p, d, t in expected), 'all four simple conductor primes retain unit residues')
    need(8*r == 2*1398020, 'positive conductor resonance')


def coefficient_limits():
    import profile_tail
    from borrowed_clock import transfer
    from finite_runs import macro
    profile_tail.main()
    K = 33143374183477518
    for start, first_Y, first_j, transient in ((27781, 47, -16, 1), (29287, 15301, -3, 3)):
        result = transfer(8, F(K), start)
        need(result is not None and result[0] == (F(K, 2**(-first_j)), first_Y), 'eight-block borrowed-clock start')
        Y, exponent, seen, values = first_Y, first_j, {}, []
        while Y not in seen:
            seen[Y] = (len(values), exponent)
            values.append((Y, exponent))
            cur, clock = Y, 0
            for _ in range(25):
                val = 3*cur+251
                e = (val & -val).bit_length()-1
                need(e >= 1, 'virtual forcing-251 odd phase')
                cur, clock = val >> e, clock+e
            Y, exponent = cur, exponent+40-clock
            need(len(values) < 100, 'virtual orbit closes within explicit bound')
        index, old_exponent = seen[Y]
        need(index == transient and len(values)-index == 8 and exponent-old_exponent == -50
             and max(e for _, e in values) == first_j, 'virtual eight-cycle loses fifty clock units')
    excesses = [macro(k, Y)[0] for k in range(41) for Y in (27781, 29287)]
    need(len(excesses) == 82 and min(excesses) == 5 and max(excesses) == 309, 'finite endpoint repair has no exact-clock case through forty fours')


def main():
    parser = evidence_parser(__doc__)
    parser.add_argument('--outdir', type=Path, default=HERE/'output')
    args = parser.parse_args()
    # The helper checks are quiet except for diagnostic discovery-era prints.
    with contextlib.redirect_stdout(io.StringIO()):
        phase_and_image_controls()
        constant_block_graph(args.outdir)
        old_state_controls()
        compressed_control()
        coefficient_limits()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
