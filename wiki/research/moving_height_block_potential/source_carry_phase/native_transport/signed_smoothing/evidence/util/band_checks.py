"""Exact native band diagnostics and source-preserving prefix transfer.

Complete native cores h12,14,16; every odd prefix through h12; specified
high sources and compression counterexamples. These finite checks establish
neither a uniform character estimate nor polynomial transfer complexity.
"""

from collections import Counter, defaultdict
from fractions import Fraction
import json

from shared import OUT, need

EPS = 1 << 44


def shortcut_word(x, h):
    n = x
    carry = count = word = 0
    for i in range(h):
        if n & 1:
            word |= 1 << i
            carry = 3 * carry + (1 << i)
            count += 1
            n = (3 * n + 1) // 2
        else:
            n //= 2
    need((n << h) == 3**count * x + carry, 'shortcut affine identity')
    return n, carry, count, word


def raw_block(x, h):
    n = x
    t = valuation = last = 0
    while valuation <= h:
        z = 3 * n + 1
        v = (z & -z).bit_length() - 1
        last = valuation
        valuation += v
        t += 1
        n = z >> v
    return n, t, valuation, last


def proper_pattern(y, height):
    z = (3 * y + 1) // 2
    pattern = 0
    for i in range(height):
        pattern |= (z & 1) << i
        z = (3 * z + 1) // 2 if z & 1 else z // 2
    return pattern


def native_rows(h):
    rows = []
    for x in range((1 << h) + 1, 1 << (h + 1), 2):
        y, t, A, last = raw_block(x, h)
        k = t - int(last == h)
        if not (100*k < 99*h and (EPS+1)*3**(k+1) > 1 << (h+45)):
            continue
        if (EPS+1)*3**t < EPS*(1 << A):
            continue
        H = (3**t*x).bit_length() - 1 - A
        if H < h:
            continue
        n, C, kk, w = shortcut_word(x, h)
        s = x - (1 << h)
        r, _, _, _ = shortcut_word(s, h)
        negative, _, _, _ = shortcut_word(s - (1 << h), h)
        need(kk == k and n == 3**k+r, 'first-h count and source lift')
        need(negative == r-3**k < 0 < r < 3**k, 'least positive residue')
        need(r == (pow(2, -h, 3**k)*C) % 3**k, 'exact residue formula')
        rows.append(dict(x=x, y=y, t=t, A=A, H=H, k=k, s=s, C=C,
                         w=w, r=r, pat=proper_pattern(y, H)))
    return rows


def complete_native_checks():
    expected = {
        12: (311, (97, 214), 52, 65, (95, 50, 2), Fraction(11, 5)),
        14: (1159, (338, 821), 251, 388, (455, 333, 161), Fraction(4)),
        16: (5118, (1624, 3494), 1095, 2029, (2282, 1956, 1213), Fraction(9, 2)),
    }
    report = {}
    for h, (N, families, source_errors, proper_errors, mid_errors, energy) in expected.items():
        rows = native_rows(h)
        need(len(rows) == N, 'complete unchanged core size')
        fc = Counter(v['t']-v['k'] for v in rows)
        need(tuple(fc[i] for i in (0, 1)) == families, 'both native families')
        groups = defaultdict(list)
        for v in rows:
            key = (v['t'], v['A'], v['H'], v['k'], v['w'] >> (h-4))
            groups[key].append(v)
        errors = [0, 0]
        for group in groups.values():
            counts = [Counter(v['s'] >> (h-1) for v in group),
                      Counter((v['pat'] >> (v['H']-1)) & 1 for v in group)]
            for mode, counts_mode in enumerate(counts):
                errors[mode] += min(counts_mode[0], counts_mode[1])
        need(errors == [source_errors, proper_errors], 'exact suffix predictor errors')
        middle = []
        for (L, R), expected_errors in zip(((2, 1), (4, 2), (6, 3)), mid_errors):
            cells = defaultdict(Counter)
            for v in rows:
                key = (v['t'], v['A'], v['H'], v['k'], v['s'] % 2**L, v['C'] % 3**R)
                cells[key][(v['pat'] >> (v['H']//2)) & 1] += 1
            error = sum(min(c[0], c[1]) for c in cells.values())
            need(error == expected_errors, 'exact mixed-window predictor errors')
            need(error*1024 > N, 'tested mixed windows exceed the proposed error')
            middle.append(dict(L=L, R=R, cells=len(cells), errors=error))
        labels = defaultdict(list)
        for v in rows:
            labels[v['t'], v['A'], v['H']].append(v)
        energies = []
        for label, group in labels.items():
            for i in range(label[2]):
                counts = Counter()
                for v in group:
                    counts[v['pat'] % 2**i] += 1-2*((v['pat'] >> i) & 1)
                E = sum(c*c for c in counts.values())
                energies.append((Fraction(E, len(group)), label, i, E, len(group)))
        peak = max(energies, key=lambda row: row[0])
        need(peak[0] == energy, 'exact maximum band energy per source')
        report[h] = dict(N=N, families=families, suffix_errors=errors,
                         middle=middle, maximum_energy=str(peak[0]),
                         energy_label=peak[1], energy_bit=peak[2])
        if h == 12:
            by_x = {v['x']: v for v in rows}
            a, b = by_x[5497], by_x[6711]
            need(all(a[key] == b[key] for key in ('t', 'A', 'H', 'k')),
                 'suffix witness native labels agree')
            need(a['w'] >> 8 == b['w'] >> 8 == 11, 'suffix witness word suffix')
            need((a['s'] >> 11) != (b['s'] >> 11), 'suffix witness source bit differs')
            need(((a['pat'] >> 12) ^ (b['pat'] >> 12)) & 1,
                 'suffix witness proper top bit differs')
            c, d = by_x[4903], by_x[5735]
            need(all(c[key] == d[key] for key in ('t', 'A', 'H', 'k')),
                 'mixed-window witness labels agree')
            need(c['s'] % 64 == d['s'] % 64 == 39 and c['C'] % 27 == d['C'] % 27 == 8,
                 'mixed-window witness state agrees')
            need(((c['pat'] >> 6) ^ (d['pat'] >> 6)) & 1,
                 'mixed-window witness target bit differs')
            report[h]['witnesses'] = [a, b, c, d]
    return report


def high_carry_checks():
    sources = [
        (1246201574395779596013403703, 15, 91),
        (1865171594038469733462965815, 8, 32),
        (6852539645233079741799, 16, 74),
        (7219136416377236271195, 64, 75),
        (41336973287698151824487, 225, 29),
        (50781706253437442251879, 13, 73),
        (60226439219176732679271, 50, 76),
        (69671172184916023106663, 9, 18),
    ]
    report = []
    for x, error, bit in sources:
        h = x.bit_length()-1
        y, t, A, last = raw_block(x, h)
        k = t-int(last == h)
        H = (3**t*x).bit_length()-1-A
        need(100*k < 99*h and (EPS+1)*3**(k+1) > 1 << (h+45), 'high count guards')
        need((EPS+1)*3**t >= EPS*(1 << A) and H >= h, 'high power and height guards')
        C = (y << A)-3**t*x
        need(0 < (C << 44) < 3**t*x, 'positive relative carry below 2^-44')
        y0 = (3**t*x) >> A
        changed = proper_pattern(y, H) ^ proper_pattern(y0, H)
        need(y-y0 == error and changed.bit_length()-1 == bit, 'reported carry sensitivity')
        if x == 6852539645233079741799:
            need(y & 1 and y0 & 1 and bit == H-1, 'odd endpoints and highest proper bit')
        report.append(dict(x=str(x), h=h, t=t, A=A, H=H, y=str(y), y0=str(y0),
                           error=error, highest_changed_proper_bit=bit))
    return report


def prefix_checks():
    # A sparse polynomial is represented by its exponent multiset. Each
    # exponent occurs once globally by the parity-word bijection.
    states = {(0, 0): [0]}
    report = []
    expected = [1, 2, 4, 8, 16, 32, 63, 121, 229, 432, 813, 1529]
    for j in range(12):
        nxt = defaultdict(list)
        for (r, k), exponents in states.items():
            for b in (0, 1):
                if j == 0 and b == 0:
                    continue
                d = b ^ (r & 1)
                u = r+d*3**k
                rr = (3*u+1)//2 if b else u//2
                kk = k+b
                for s in exponents:
                    ss = s+d*2**j
                    n, _, count, _ = shortcut_word(ss, j+1)
                    need(n == rr and count == kk and 0 < rr < 3**kk,
                         'prefix transfer agrees with direct integer iteration')
                    nxt[rr, kk].append(ss)
        states = nxt
        all_sources = [s for exponents in states.values() for s in exponents]
        need(sorted(all_sources) == list(range(1, 1 << (j+1), 2)),
             'all odd sources exactly once after state merging')
        need(len(states) == expected[j], 'reported compressed state count')
        if j == 6:
            need(sorted(states[11, 3]) == [49, 51], 'exact source-state merge')
        report.append(dict(h=j+1, sources=len(all_sources), states=len(states)))
    for j, q, s1, s2, C1, C2, r1, r2 in [
        (4, 2, 7, 11, 19, 23, 13, 20),
        (6, 4, 1, 17, 37, 53, 1, 8),
        (8, 6, 5, 69, 121, 185, 1, 8),
    ]:
        a, b = shortcut_word(s1, j), shortcut_word(s2, j)
        need(a[:3] == (r1, C1, 3) and b[:3] == (r2, C2, 3), 'low-state witness data')
        need(s1 % 2**q == s2 % 2**q and C1 % 2**q == C2 % 2**q,
             'low-state compression collision')
        need((r1 ^ r2) & 1, 'opposite quotient parities require different extension bits')
    return report


def main():
    report = dict(native=complete_native_checks(), high=high_carry_checks(),
                  prefix=prefix_checks())
    (OUT/'band_checks.json').write_text(json.dumps(report, indent=2))
    print('PASS exact native band errors, carry sensitivity, least residues and source multiplicity transfer')


if __name__ == '__main__':
    main()
