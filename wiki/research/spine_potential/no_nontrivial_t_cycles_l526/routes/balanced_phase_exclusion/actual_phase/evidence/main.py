"""Exact author checks for located actual-phase packets and their failures.

From the repository root run:
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/evidence/main.py

Default and --quick agree. Check all balanced laws for A<=10, full-conductor
signed refinements, dyadic packet bounds, the (28,17) plateau, and the central
involution/order witness. Include positive trivial closures, the translated
mod-5 law, the negative (11,7) cycle and its 3x-1 twin, finite inherited profile
controls, all 30 small crossing cells, and the retained crossing transport
counterexamples and gains at (24,14). Check both unit transports at all
cuts through length ten, exact long-return joins at (24,14) and (48,28),
and binary/ternary precision and actual two-sided joins at (12,6), (24,14),
and (40,24). Adaptive radix checks retain complete original laws at (24,14),
(40,23), and (48,28), including the four-word positive-increment witness.
Required inputs are in assets/ beside this file.
Coarse controls independently verify entry through 200000, a large positive
BULK-cell wrap, the literal address dictionary, and inverse-transfer identities
with exact geometric exponent sums through four ternary levels.
Integer/Fraction arithmetic only; Python and tools, no external data, no files
written. Expected runtime: under a minute. Finite checks are not an eventual
phase estimate; the packet and capacity inequalities have prose proofs.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path

from util.crossing_checks import (
    chain_check,
    scalar_counterexample_check,
    small_flux_check,
    transport_check,
)
from util.regular_checks import pullback_check, regular_incidence_check
from util.adaptive_checks import retained_checks, terminal_control
from util.coarse_checks import coarse_checks
from util.return_checks import long_join, precision_witness, unit_controls, unit_join

from tools import Checker, evidence_parser


def carry(word: tuple[int, ...]) -> int:
    return sum(2**i * 3**sum(word[i + 1:]) for i, bit in enumerate(word) if bit)


def carries(length: int) -> list[list[int]]:
    laws: list[list[int]] = [[0]]
    for i in range(length):
        new: list[list[int]] = [[] for _ in range(i + 2)]
        for k, values in enumerate(laws):
            new[k].extend(values)
            new[k + 1].extend(3 * x + 2**i for x in values)
        laws = new
    return laws


@dataclass
class Fiber:
    j: int
    p: Fraction
    left: list[int]
    right: list[int]

    @property
    def denominator(self) -> int:
        return len(self.left) * len(self.right)


def locate(a: int, k: int, j: int, left: list[int], right: list[int],
           p: Fraction, target: int = 0) -> Fiber:
    h, b = a // 2, a - a // 2
    d = abs(2**a - 3**k)
    du, dv = 2**h - 3**j, 2**b - 3**(k - j)
    return Fiber(
        j, p,
        [3**(k - j) * (2 * x - 3 * du) % d for x in left],
        [(-2**h * (2 * y - 3 * dv) + 2 * target) % d for y in right],
    )


def balanced(a: int, k: int, target: int = 0) -> list[Fiber]:
    h, b = a // 2, a - a // 2
    left, right = carries(h), carries(b)
    return [
        locate(a, k, j, left[j], right[k - j],
               Fraction(comb(h, j) * comb(b, k - j), comb(a, k)), target)
        for j in range(max(0, k - b), min(h, k) + 1)
    ]


def counters(f: Fiber, modulus: int, s: int) -> tuple[Counter[int], Counter[int]]:
    """Common intervals [floor(i modulus/2^s), floor((i+1) modulus/2^s))."""
    bins = 2**s
    return (Counter(((x + 1) * bins - 1) // modulus for x in f.left),
            Counter(((x + 1) * bins - 1) // modulus for x in f.right))


def overlap(fs: list[Fiber], d: int, modulus: int, s: int) -> Fraction:
    value = Fraction()
    bins = 2**s
    for f in fs:
        left, right = counters(f, modulus, s)
        for i in left.keys() & right.keys():
            size = (i + 1) * modulus // bins - i * modulus // bins
            value += Fraction(d * left[i] * right[i], f.denominator * size) * f.p
    return value


def signed_increment(fs: list[Fiber], d: int, s: int) -> Fraction:
    value = Fraction()
    for f in fs:
        left, right = counters(f, d, s)
        lc, rc = counters(f, d, s + 1)
        for i in left.keys() & right.keys():
            lo, mid, hi = (i * d // 2**s, (2 * i + 1) * d // 2**(s + 1),
                           (i + 1) * d // 2**s)
            if mid == lo or mid == hi:
                continue
            r = Fraction(mid - lo, hi - lo)
            dl, dr = lc[2 * i] - r * left[i], rc[2 * i] - r * right[i]
            value += d * f.p * dl * dr / ((hi - lo) * r * (1 - r) * f.denominator)
    return value


def packet(fs: list[Fiber], d: int, u: int, s: int, t: int, loss: Fraction
           ) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Return exact next overlap, bound, separated charge, exception charge."""
    q, separated, exceptional = Fraction(), Fraction(), Fraction()
    branches = 2**t
    for f in fs:
        left, right = counters(f, u, s)
        lc, rc = counters(f, u, s + t)
        for i in left.keys() & right.keys():
            child_l = [lc[branches * i + c] for c in range(branches)]
            child_r = [rc[branches * i + c] for c in range(branches)]
            weight = Fraction(d * left[i] * right[i],
                              f.denominator * (u // 2**s)) * f.p
            q += weight
            if all(l * r == 0 for l, r in zip(child_l, child_r)):
                separated += weight
            else:
                vl = branches * sum(Fraction(x, left[i])**2 for x in child_l) - 1
                vr = branches * sum(Fraction(x, right[i])**2 for x in child_r) - 1
                flat_max = min(Fraction(max(child_l), left[i]),
                               Fraction(max(child_r), right[i])) <= loss / branches
                if not flat_max and vl * vr > (loss - 1)**2:
                    exceptional += weight
    bound = loss * (q - separated) + (branches - loss) * exceptional
    return overlap(fs, d, u, s + t), bound, separated, exceptional


def paired_nodes(fs: list[Fiber], modulus: int, s: int) -> list[tuple[int, int, int, int]]:
    result = []
    for f in fs:
        left, right = counters(f, modulus, s)
        result.extend((f.j, i, left[i], right[i]) for i in left.keys() & right.keys())
    return sorted(result)


def trajectory(start: int, length: int, offset: int = 1) -> tuple[int, str]:
    word = []
    x = start
    for _ in range(length):
        bit = x % 2
        word.append(str(bit))
        x = (3 * x + offset) // 2 if bit else x // 2
    return x, ''.join(word)


def profile_words(profile: tuple[int, ...]) -> list[tuple[int, ...]]:
    choices = {0: [(0, 0)], 1: [(1, 0), (0, 1)], 2: [(1, 1)]}
    return [sum(pairs, ()) for pairs in product(*(choices[k] for k in profile))]


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    data = json.loads((Path(__file__).parent / 'assets' / 'controls.json').read_text())
    counts_ok = merges_ok = embedding_ok = adaptive_ok = True
    cells = 0
    for a in range(1, 11):
        full = carries(a)
        for k in range(a + 1):
            cells += 1
            delta, d = 2**a - 3**k, abs(2**a - 3**k)
            fs = balanced(a, k)
            m = (d - 1).bit_length()
            u = 2**m
            h = sum(x % d == 0 for x in full[k])
            counts_ok &= sum(f.p for f in fs) == 1
            embedding_ok &= overlap(fs, d, u, 0) == Fraction(d, u)
            embedding_ok &= overlap(fs, d, u, m) == Fraction(d * h, comb(a, k))
            for block in (1, 2):
                adaptive_ok &= terminal_control(
                    [(f.p, f.left, f.right) for f in fs], d, 2**(m // 2), block,
                    Fraction(d * h, comb(a, k)))
            for word in product((0, 1), repeat=a):
                if sum(word) != k:
                    continue
                cut = a // 2
                j = sum(word[:cut])
                du, dv = 2**cut - 3**j, 2**(a - cut) - 3**(k - j)
                alpha, beta = 3**(k - j), 2**cut
                merges_ok &= alpha * du + beta * dv == delta
                merges_ok &= (alpha * (2 * carry(word[:cut]) - 3 * du)
                              + beta * (2 * carry(word[cut:]) - 3 * dv)
                              == 2 * carry(word) - 3 * delta)
    checks.check('all 65 small cells: exact weights and full closing counts',
                 cells == 65 and counts_ok and embedding_ok)
    checks.check('literal offsets and both local conductors through a balanced merge', merges_ok)
    checks.check('adaptive radix endpoints retain all 65 small hypergeometric laws and their atoms',
                 adaptive_ok)
    refinement_ok = packet_ok = cap_ok = True
    for a, k in ((6, 3), (11, 7), (22, 13), (28, 17)):
        d = abs(2**a - 3**k)
        m, fs = (d - 1).bit_length(), balanced(a, k)
        u = 2**m
        previous_cap = sum(min(len(f.left), len(f.right)) for f in fs)
        for s in range(m):
            refinement_ok &= (overlap(fs, d, d, s + 1) - overlap(fs, d, d, s)
                              == signed_increment(fs, d, s))
            t = min(2, m - s)
            next_q, upper, _, _ = packet(fs, d, u, s, t, Fraction(3, 2))
            packet_ok &= next_q <= upper
            cap = sum(min(l, r) for _, _, l, r in paired_nodes(fs, u, s + 1))
            cap_ok &= cap <= previous_cap
            previous_cap = cap
    checks.check('signed refinements retain their exact signs at four control cells', refinement_ok)
    checks.check('located flat/separated/exceptional packet bound', packet_ok)
    checks.check('integer nonlinear overlap capacity is nonincreasing', cap_ok)

    trivial = balanced(6, 3)
    checks.check('trivial closures and both singleton weights survive',
                 [f.p for f in trivial] == [Fraction(x, 20) for x in (1, 9, 9, 1)]
                 and overlap(trivial, 37, 64, 6) == Fraction(37, 10))
    checks.check('translated {1,2,4} modulo five changes the actual target',
                 sorted(carries(3)[1]) == [1, 2, 4]
                 and overlap(balanced(3, 1), 5, 8, 3) == 0
                 and overlap(balanced(3, 1, target=1), 5, 8, 3) == Fraction(5, 3))
    end, negative_word = trajectory(-17, 11)
    checks.check('actual negative cycle is retained outside the positive hypotheses',
                 end == -17 and negative_word.count('1') == 7
                 and carry(tuple(map(int, negative_word))) == 2363
                 and overlap(balanced(11, 7), 139, 256, 8) > 0)
    twin_end, twin_word = trajectory(17, 11, offset=-1)
    checks.check('the positive 3x-1 twin retains the same negative conductor',
                 twin_end == 17 and twin_word == negative_word
                 and 2**11 - 3**7 == -139 and -2363 == 17 * (-139))

    p = data['plateau']
    a, k, d = p['A'], p['K'], p['D']
    fs, u, n = balanced(a, k), 2**a, comb(a, k)
    word_ok = d == 2**a - 3**k and n == p['N'] and 7 * k > 4 * a and 2 * 3**k <= 2**a
    for row in p['pairs']:
        uw, vw = tuple(map(int, row['u'])), tuple(map(int, row['v']))
        f = locate(a, k, row['j'], [carry(uw)], [carry(vw)], Fraction(1))
        word_ok &= (len(uw) == len(vw) == a // 2 and sum(uw) == row['j']
                    and sum(vw) == k - row['j']
                    and [carry(uw), carry(vw), *f.left, *f.right]
                    == [row['Su'], row['Sv'], row['x'], row['y']])
    checks.check('both retained plateau words and their full-conductor addresses', word_ok)
    plateau_ok = True
    for s in (24, 25, 26):
        expected = sorted((row['j'], row['x'] // (u // 2**s), 1, 1) for row in p['pairs'])
        plateau_ok &= paired_nodes(fs, u, s) == expected
        plateau_ok &= overlap(fs, d, u, s) == Fraction(2 * d, n * (u // 2**s))
    plateau_ok &= paired_nodes(fs, u, 27) == []
    checks.check('whole-mixture dyadic plateau and exact terminal separation', plateau_ok)
    conductor_plateau = True
    for s in (23, 24, 25):
        row = p['pairs'][1]
        i = ((row['x'] + 1) * 2**s - 1) // d
        conductor_plateau &= paired_nodes(fs, d, s) == [(row['j'], i, 1, 1)]
        conductor_plateau &= (i + 1) * d // 2**s - i * d // 2**s == 2**(27 - s)
    conductor_plateau &= paired_nodes(fs, d, 26) == []
    checks.check('separate conductor-partition plateau', conductor_plateau)
    _, _, sep, exc = packet(fs, d, u, 24, 2, Fraction(3, 2))
    checks.check('plateau refutes a zero-exception flat-or-separated supplier',
                 sep == 0 and exc == overlap(fs, d, u, 24))

    order = data['order']
    a, k = order['a'], order['k']
    q, b = 2**a, 3**k
    low, high = Fraction(b - 2**k, q - b), Fraction(2**(a - k) * (b - 2**k), q - b)
    checks.check('order counterexample lies in its actual integer boundary window',
                 [-(low.numerator // -low.denominator), high.numerator // high.denominator]
                 == order['window']
                 and [trajectory(x, a) for x in order['starts']]
                 == list(zip(order['ends'], order['words']))
                 and all(w.count('1') == k for w in order['words'])
                 and all(low <= x <= high for x in order['starts'] + order['ends'])
                 and order['starts'][0] < order['starts'][1]
                 and order['ends'][0] > order['ends'][1]
                 and 7 * k > 4 * a and 2 * b**2 <= q**2)
    involution_ok = True
    for a in range(2, 9):
        for k in range(1, a + 1):
            q, b = 2**a, 3**k
            if b >= q:
                continue
            d = q*q - b*b
            r = -q * pow(b, -1, d) % d
            involution_ok &= r*r % d == 1 and (r + 1) % (q - b) == 0 and (r - 1) % (q + b) == 0
            for s in carries(a)[k]:
                involution_ok &= ((q + b) * s % d == 0) == (s % (q - b) == 0)
    checks.check('central involution retains both factors and the repetition diagonal', involution_ok)

    profile_ok = True
    for profile in [(0,) * (3 * r) + (1,) * (4 * r) + (2,) * (5 * r) for r in (1, 2, 3)] + [
            (2, 1, 1, 1) * r for r in (1, 2, 3)]:
        cut = len(profile) // 2
        left, right = profile_words(profile[:cut]), profile_words(profile[cut:])
        a, k, j = 2 * len(profile), sum(profile), sum(profile[:cut])
        f = locate(a, k, j, [carry(w) for w in left], [carry(w) for w in right], Fraction(1))
        d, m = abs(2**a - 3**k), (abs(2**a - 3**k) - 1).bit_length()
        profile_ok &= overlap([f], d, 2**m, m) == 0
        profile_ok &= all(carry(uw + vw) % d != 0 for uw in left for vw in right)
    checks.check('inherited positive-peak and forbidden-midpoint profiles: literal finite controls', profile_ok)
    checks.check('source translations and reflection retain exact half-open grid addresses', pullback_check())
    checks.check('two-grid regular recurrence, terminal overlap, and necessary factor two',
                 regular_incidence_check())
    coarse_atom = locate(6, 3, 1, [carry((0, 1, 0))], [carry((1, 0, 1))], Fraction(1))
    checks.check('coarse terminal charge retains its mesh-width factor at an actual closure',
                 coarse_atom.left == coarse_atom.right
                 and overlap([coarse_atom], 37, 64, 3) == Fraction(37, 8)
                 and overlap([coarse_atom], 37, 64, 6) == 37)
    flux_ok, flux_cells = small_flux_check()
    checks.check('all admissible crossing cells A=4..12: offsets, flux, transport, repetitions',
                 flux_ok and flux_cells == 30)
    crossing = json.loads((Path(__file__).parent / 'assets' / 'crossing.json').read_text())
    checks.check('even-weight crossing cell: no fixed real signed scalar coefficient',
                 scalar_counterexample_check(crossing))
    checks.check('complete first-return joint counts and surviving short-return witness',
                 transport_check(crossing))
    checks.check('successive crossing gains and exact persistent nonclosing coarse orbit',
                 chain_check(crossing))
    returns = json.loads((Path(__file__).parent / 'assets' / 'return_precision.json').read_text())
    unit_ok, fold_ok, unit_count = unit_controls()
    checks.check('forward and backward unit transports at every cut through length ten',
                 unit_ok and unit_count == 16380)
    checks.check('binary prefix and ternary suffix fold congruences at every positive small cut',
                 fold_ok)
    checks.check('complete actual-address joins for the long class at (24,14) and (48,28)',
                 all(long_join(row) for row in returns['long_returns']))
    unit_results = [unit_join(row) for row in returns['unit_rotations']]
    checks.check('complete forward counts and binary majorants with the trivial repeated control',
                 all(row[0] for row in unit_results))
    checks.check('mixed divisibility and actual two-sided survival counts at (12,6), (24,14), (40,24)',
                 all(row[1] for row in unit_results))
    middle = returns['unit_rotations'][1]
    checks.check('fair-bit and both one-digit normalized suppliers fail at actual addresses',
                 2 * middle['binary'][2] > middle['binary'][1]
                 and 2 * middle['forward'][2] > middle['forward'][1]
                 and 2 * middle['mixed'][2][0] > middle['mixed'][1][0]
                 and 3 * middle['mixed'][1][1] > middle['mixed'][1][0])
    checks.check('ternary credit separates the retained nonclosing binary plateau',
                 precision_witness(returns['binary_plateau']))
    adaptive = json.loads((Path(__file__).parent / 'assets' / 'adaptive_packets.json').read_text())
    for name, passed in retained_checks(adaptive).items():
        checks.check(name, passed)
    special_ok = True
    for a, k, target in ((3, 1, 0), (3, 1, 1), (11, 7, 0), (12, 6, 0)):
        d = abs(2**a - 3**k)
        fs = balanced(a, k, target)
        atom = Fraction(d * sum((value - target) % d == 0 for value in carries(a)[k]),
                        comb(a, k))
        special_ok &= terminal_control([(f.p, f.left, f.right) for f in fs],
                                       d, 2**((d - 1).bit_length() // 2), 4, atom)
    checks.check('adaptive refinement preserves translated targets, the negative cycle, and repetitions',
                 special_ok)
    coarse = json.loads((Path(__file__).parent / 'assets' / 'coarse_bulk.json').read_text())
    for name, passed in coarse_checks(coarse).items():
        checks.check(name, passed)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
