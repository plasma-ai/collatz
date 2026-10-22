#!/usr/bin/env python3
"""Reconstruct the literal tower and test the finite Mahler diagnostics.

Domain: eleven word blocks; sixty symbolic blocks; q=1..4, every start;
dyadic order <=4, polynomial degree <=64, coefficients through degree 20000.
Arithmetic: stdlib integers, sparse polynomials, exact finite fields, and
binary row reduction. The only package dependency is tools.Checker/parser.
Run from the repository root with uv run --no-sync python <this file>.
Expected runtime: under a minute on a typical workstation. --quick uses
the same coverage. --output writes disposable JSON only to an explicit path.
No finite diagnostic proves the all-level obstruction or seed irrationality;
the all-level argument is L781's prose proof.
"""

from __future__ import annotations

from collections import defaultdict
import json
from math import gcd, isqrt
from pathlib import Path
import time

from tools import Checker, evidence_parser


def tower(block_count: int, *, constant_slack: int | None = None) -> tuple[list[int], list[dict]]:
    """Only the displayed floor recurrence defines this construction."""
    runs: list[int] = []
    blocks: list[dict] = []
    position = 0
    for i in range(1, block_count + 1):
        length = 1 << (i + 4)
        slack = 25 * (i + 1) if constant_slack is None else constant_slack
        heads = [3 * length]
        cascade = []
        while heads[-1] > slack:
            depth = (heads[-1] - 3) // 5
            if depth <= 0:
                raise ValueError('nonpositive cascade run')
            cascade.append(depth)
            heads.append(heads[-1] - 2 * depth - 2)
        a = len(runs)
        ordered = list(reversed(cascade)) + [length]
        runs.extend(ordered)
        span = sum(ordered) + len(ordered)
        blocks.append(dict(i=i, L=length, kappa=slack, u=heads[-1],
                           heads=heads, a=a, b=len(runs) - 1,
                           n=position, t=position + span - length,
                           N=position + span, r=len(cascade)))
        position += span
    return runs, blocks


def word_from_runs(runs: list[int]) -> bytearray:
    word = bytearray()
    for depth in runs:
        word.append(0)
        word.extend(b'\x01' * depth)
    return word


def pd_inventory(word: bytearray) -> tuple[list[int], set[int]]:
    depths = [0] * len(word)
    best = -10 * len(word)
    pd: set[int] = set()
    depth = 0
    for p in range(len(word) - 1, -1, -1):
        depth = depth + 1 if word[p] else 0
        depths[p] = depth
        score = 3 * depth - 2 * p
        if score >= best:
            pd.add(p)
        best = max(best, score)
    return depths, pd


def replay(seed: int, word: bytearray, n: int) -> bool:
    for p in range(n):
        bit = seed & 1
        if bit != word[p]:
            return False
        seed = (3 * seed + 1) // 2 if bit else seed // 2
    return True


def factors(bits: bytearray, length: int) -> dict[int, int]:
    """First occurrence; the first word digit is the high bit of a code."""
    mask = (1 << length) - 1
    code = 0
    positions: dict[int, int] = {}
    for p, bit in enumerate(bits):
        code = ((code << 1) | bit) & mask
        if p + 1 >= length:
            positions.setdefault(code, p + 1 - length)
    return positions


def rank_f2(rows: list[int]) -> int:
    pivots: dict[int, int] = {}
    for row in rows:
        while row:
            p = row.bit_length() - 1
            if p in pivots:
                row ^= pivots[p]
            else:
                pivots[p] = row
                break
    return len(pivots)


def kernel_ranks(bits: bytearray, depth: int, width: int) -> list[int]:
    rows = []
    ranks = []
    for a in range(depth + 1):
        step = 1 << a
        for residue in range(step):
            if residue + (width - 1) * step >= len(bits):
                raise ValueError('insufficient common kernel prefix')
            rows.append(sum(bits[residue + k * step] << k for k in range(width)))
        ranks.append(rank_f2(rows))
    return ranks


def signed_group(support: list[int], first: int, last: int) -> dict[int, int]:
    terms: dict[int, int] = defaultdict(int)
    for j in range(first, last + 1):
        terms[support[j - 1] if j else 0] += 1 << j
        terms[support[j]] -= 1 << j
    return {e: c for e, c in terms.items() if c}


def collected_group(support: list[int], first: int, last: int) -> dict[int, int]:
    return {support[first - 1] if first else 0: 1 << first,
            **{support[j]: 1 << j for j in range(first, last)},
            support[last]: -(1 << last)}


def polynomial_probe(support: list[int], prime: int, cutoff: int,
                     selected: set[int] | None = None) -> dict:
    """Rows above deg Q remove Q; every supplied coefficient is exact."""
    rows: dict[int, dict[int, int]] = defaultdict(dict)
    for a in range(5):
        scale = 1 << a
        for j, exponent in enumerate(support):
            if scale * exponent > cutoff:
                break
            coefficient = pow(2, j, prime)
            for shift in range(65):
                n = scale * exponent + shift
                if 64 < n <= cutoff:
                    rows[n][65 * a + shift] = coefficient
    pivots: dict[int, dict[int, int]] = {}
    witnesses = []
    for exponent, raw in sorted(rows.items()):
        if selected is not None and exponent not in selected:
            continue
        row = raw.copy()
        while row:
            lead = min(row)
            if lead not in pivots:
                inv = pow(row[lead], -1, prime)
                pivots[lead] = {k: v * inv % prime for k, v in row.items()}
                witnesses.append(exponent)
                break
            scalar = row[lead]
            for k, v in pivots[lead].items():
                updated = (row.get(k, 0) - scalar * v) % prime
                if updated:
                    row[k] = updated
                else:
                    row.pop(k, None)
        if len(pivots) == 325:
            break
    return dict(prime=prime, cutoff=cutoff, rank=len(pivots),
                columns=325, pivot_exponents=witnesses,
                coefficient_row_count=len(rows))


def main() -> int:
    parser = evidence_parser(__doc__ or '')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    started = time.monotonic()
    check = Checker(quiet=True)
    assets = Path(__file__).resolve().parent / 'assets' / 'witnesses.json'
    witness = json.loads(assets.read_text())
    runs, blocks = tower(11)
    word = word_from_runs(runs)
    support = []
    for d in runs:
        support.append((support[-1] if support else 0) + d)
    check.check('literal length', len(word) == blocks[-1]['N'])

    # The bitwise ledger and run-Horner telescope are separate calculations.
    run_ends = {s + j + 1: j for j, s in enumerate(support)}
    starts = {s - runs[j] + j + 1: j for j, s in enumerate(support)}
    block_ends = {b['N']: b for b in blocks}
    ledgers = {}
    qualities = []
    errors = []
    c = ones = 0
    power3 = 1
    horner = 1
    deleted_carry = 0
    for p, bit in enumerate(word):
        if p in starts:
            j = starts[p]
            numerator = c + (1 << p)
            common = gcd(numerator, power3)
            height = max(numerator // common, power3 // common)
            errors.append((p + runs[j], numerator, power3))
            qualities.append(dict(kind='one_tail', run=j, t=p, d=runs[j],
                                  O=ones, error_v=p + runs[j],
                                  height_floor_log2=height.bit_length() - 1,
                                  height_bits=height.bit_length(), gcd3=common,
                                  below_one=height > (1 << (p + runs[j]))))
            check.check(f'unit-gap reduced denominator run {j}', common == 1)
        if bit:
            c = 3 * c + (1 << p)
            ones += 1
            power3 *= 3
            deleted_carry *= 3
        n = p + 1
        if n in run_ends:
            j = run_ends[n]
            horner = pow(3, runs[j]) * horner + (1 << (j + support[j]))
            rhs = 2 * (horner - (1 << (j + support[j] + 1)))
            check.check(f'finite terminal-corrected telescope {j}', c == rhs)
            height = max(c, power3)
            errors.append((n + 1, c, power3))
            check.check(f'raw truncation reduced {j}', gcd(c, power3) == 1)
            qualities.append(dict(kind='raw', run=j, N=n, O=ones,
                                  error_v=n + 1, height_bits=height.bit_length(),
                                  height_floor_log2=height.bit_length() - 1,
                                  below_one=height > (1 << (n + 1))))
        if n in block_ends:
            ledgers[n] = (c, ones, power3)
    check.check('odd-branch deletion rebuilds zero carry', deleted_carry == 0)
    check.check('nondeleted telescope nonzero', c != 0)

    beta = []
    residues = {}
    for block in blocks:
        n = block['N']
        cn, on, pn = ledgers[n]
        modulus = 1 << n
        residue = (-cn * pow(pn, -1, modulus)) % modulus
        residues[n] = residue
        check.check(f'orbit replay block {block["i"]}', replay(residue, word, n))
        beta.append([n, residue.bit_length() - 1])
    expected = [[64, 63], [190, 189], [470, 464], [1061, 1058],
                [2282, 2281], [4772, 4771], [9807, 9806],
                [19945, 19943], [40302, 40300]]
    check.check('nine literal beta values', beta[:9] == expected)
    n = blocks[-1]['N']
    seed = residues[n]
    check.check('retained seed domain', witness['word_blocks'] == 11 and
                witness['word_length'] == n)
    check.check('retained seed residue', int(witness['seed_hex'], 16) == seed)
    for error_order, numerator, denominator in errors:
        if error_order < n:
            mask = (1 << (error_order + 1)) - 1
            check.check('error valuation from longer seed prefix',
                        ((seed & mask) * (denominator & mask) + numerator) & mask
                        == 1 << error_order)
    # Byte conversion avoids repeatedly shifting the entire large integer.
    packed = seed.to_bytes((n + 7) // 8, 'little')
    bits = bytearray((packed[p // 8] >> (p % 8)) & 1 for p in range(n))
    complexity = []
    factor_witnesses = {}
    for length in range(1, 13):
        positions = factors(bits, length)
        complexity.append(len(positions))
        check.check(f'all seed factors length {length}', len(positions) == 1 << length)
        if length == 12:
            factor_witnesses = positions
            retained = {int(k): v for k, v in witness['factor12_first_positions'].items()}
            check.check('retained factor witnesses', retained == positions)
    input_complexity = [len(factors(word, length)) for length in range(1, 17)]
    check.check('parity complexity exceeds n+1 at length thirteen',
                input_complexity[:12] == list(range(2, 14)) and input_complexity[12] == 15)
    ranks = kernel_ranks(bits, 7, 512)
    control = bytearray(p.bit_count() % 2 for p in range(len(word)))
    control_ranks = kernel_ranks(control, 7, 512)
    check.check('cumulative kernel ranks', ranks == [(1 << (a + 1)) - 1 for a in range(8)])
    check.check('Thue-Morse kernel control', control_ranks == [1] + [2] * 7)
    cn, on, pn = ledgers[n]
    mutant = (-(cn + (1 << 17)) * pow(pn, -1, 1 << n)) % (1 << n)
    changed = seed ^ mutant
    check.check('mutation preserves bits below 17', changed % (1 << 17) == 0)
    check.check('mutation flips bit 17', (changed >> 17) & 1 == 1)
    check.check('higher mutation bits also change', changed != 1 << 17)
    higher = changed >> 18
    mutation = dict(first_change=(changed & -changed).bit_length() - 1,
                    next_change=18 + (higher & -higher).bit_length() - 1,
                    changed_count=changed.bit_count(), precision=n)

    depths, pd = pd_inventory(word)
    floors = []
    for block, nxt in zip(blocks, blocks[1:]):
        floor = (nxt['u'] + 2) // 5
        expected_pd = {block['t'] + ell for ell in range(block['L'])
                       if block['L'] - ell >= floor}
        actual = {p for p in pd if block['n'] <= p < nxt['n']}
        check.check(f'padded pd inventory block {block["i"]}', actual == expected_pd)
        floors.append(min(depths[p] for p in actual))
    nine_word = word[:blocks[8]['N']]
    cut_depth, cut_pd = pd_inventory(nine_word)
    cut_min = min(cut_depth[p] for p in cut_pd if p >= blocks[8]['n'])
    check.check('cut block nine cannot certify its floor', cut_min == 1 and floors[8] > 1)
    mutant_runs, mutant_blocks = tower(4, constant_slack=8)
    md, mpd = pd_inventory(word_from_runs(mutant_runs))
    q_witnesses = [(p, md[p]) for p in sorted(mpd)
                   if mutant_blocks[1]['n'] <= p < mutant_blocks[-1]['n'] and md[p] < 3]
    check.check('slack deletion pd control', (233, 2) in q_witnesses)

    symbolic_runs, symbolic_blocks = tower(60)
    ss = []
    for d in symbolic_runs:
        ss.append((ss[-1] if ss else 0) + d)
    for block in symbolic_blocks:
        a, b = block['a'], block['b']
        check.check('minimum gap bound', min(symbolic_runs[a:b + 1]) >=
                    (block['kappa'] - 3) // 5)
        for old, new in zip(block['heads'], block['heads'][1:]):
            check.check('head recurrence lower bound', 5 * new >= 3 * old - 4)
    defects = []
    for i in (10, 14, 18, 30, 60):
        a = symbolic_blocks[i - 1]['a']
        defects.append(dict(i=i, r=symbolic_blocks[i - 1]['r'],
                            R12_base2=ss[a + 12] - 2 * ss[a]))
    check.check('prethreshold positive defect', defects[0]['R12_base2'] == 566)
    group_rows = []
    for q in range(1, 5):
        for start in range(1, q + 1):
            groups = []
            for lo in range(start - 1, 24 - q + 1, q):
                first = symbolic_blocks[lo]['a']
                last = symbolic_blocks[lo + q - 1]['b']
                direct = signed_group(ss, first, last)
                collected = collected_group(ss, first, last)
                check.check(f'q={q} start={start} group={len(groups)}', direct == collected)
                groups.append(dict(first_block=lo + 1, first_run=first, last_run=last,
                                   terms=sorted(direct.items())))
            group_rows.append(dict(q=q, start=start, groups=groups))
    check.check('all ten grouping starts', len(group_rows) == 10)

    prime = 65521
    check.check('probe modulus prime', all(prime % d for d in range(2, isqrt(prime) + 1)))
    probe = polynomial_probe(ss, prime, 20000)
    check.check('dyadic polynomial box full sampled rank', probe['rank'] == 325)
    selected = witness['polynomial_pivot_exponents']
    check.check('retained matrix row domain', len(selected) == 325 and
                len(set(selected)) == 325 and all(64 < e <= 20000 for e in selected))
    check.check('retained matrix witness rank',
                polynomial_probe(ss, prime, 20000, set(selected))['rank'] == 325)
    geometric = [1 << j for j in range(16)]
    positive_probe = polynomial_probe(geometric, prime, 20000)
    check.check('known Mahler positive control has deficient rank', positive_probe['rank'] < 325)
    geo_coeffs = {1 << j: 1 << j for j in range(16)}
    check.check('positive control H-2H(x^2)=x',
                all(geo_coeffs.get(e, 0) -
                    (2 * geo_coeffs.get(e // 2, 0) if e % 2 == 0 else 0) == (e == 1)
                    for e in range(20001)))
    for row in qualities:
        if row['run'] >= blocks[2]['a']:
            check.check('quality below one past block two', row['below_one'])
    check.check('exact finite quality exceptions',
                [(row['kind'], row['run']) for row in qualities if not row['below_one']]
                == [('one_tail', j) for j in range(3)])

    report = dict(word_blocks=11, word_length=n, beta=beta, pd_floors=floors,
                  cut_block9_minimum=cut_min, slack_mutation=q_witnesses[0],
                  seed_hex=hex(seed), seed_complexity=complexity,
                  parity_complexity=input_complexity, kernel_width=512,
                  kernel_ranks=ranks, thue_morse_ranks=control_ranks,
                  factor12_first_positions=factor_witnesses, mutation=mutation,
                  qualities=qualities, groups=group_rows, defects=defects,
                  polynomial_probe=probe, positive_control_probe=positive_probe)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + '\n')
    print('BETA', beta)
    print('SEED COMPLEXITY', complexity)
    print('PARITY COMPLEXITY', input_complexity)
    print('KERNEL', ranks, 'THUE-MORSE', control_ranks)
    print('MUTATION', mutation)
    print('PD FLOORS', floors, 'CUT BLOCK 9', cut_min)
    print('POLYNOMIAL RANK', probe['rank'], 'CONTROL', positive_probe['rank'],
          'LAST PIVOT', probe['pivot_exponents'][-1])
    print('DEFECTS', defects)
    print('ELAPSED_SECONDS', round(time.monotonic() - started, 2))
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
