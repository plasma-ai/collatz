"""Exact guard, control, canonical-residue and finite-cycle diagnostics.

All arithmetic is exact and single-threaded. This does not prove Collatz.
"""
from collections import Counter
from fractions import Fraction
from cylinders import cylinder_survivors
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent

def v2(x):
    if not x:
        raise AssertionError('x')
    return (abs(x) & -abs(x)).bit_length() - 1

def native_affine(w, a=3, e=1):
    p, d, c = (1, 1, 0)
    for b in w:
        if b == '1':
            p, c = (a * p, a * c + e * d)
        d *= 2
    return (p, d, c)

def native_replay(x, w, a=3, e=1):
    rows = [x]
    for b in w:
        if not (x > 1 and x % 2 == int(b)):
            raise AssertionError((x, w, a, e))
        x = x // 2 if b == '0' else (a * x + e) // 2
        if not x > 0:
            raise AssertionError('x > 0')
        rows.append(x)
    return rows

def aff(w, a=81, c=65):
    p, d, q = (1, 1, 0)
    for b in w:
        if b == 'g':
            p, q, d = (a * p, a * q + c * d, 64 * d)
        else:
            if not b == 'h':
                raise AssertionError("b == 'h'")
            d *= 2
    return (p, d, q)

def replay(x, w, a=81, c=65):
    rows = [x]
    for b in w:
        if b == 'h':
            if not x % 2 == 0:
                raise AssertionError('x % 2 == 0')
            x //= 2
        else:
            if not (x % 2 and (a * x + c) % 64 == 0):
                raise AssertionError('x % 2 and (a * x + c) % 64 == 0')
            x = (a * x + c) // 64
        if not x > 0:
            raise AssertionError('x > 0')
        rows.append(x)
    return rows

def canonical(w, a=81, c=65):
    p, d, q = aff(w, a, c)
    r = -q * pow(p, -1, d) % d
    if r == 0:
        r = d
    end = (p * r + q) // d
    rows = replay(r, w, a, c)
    if not end == rows[-1]:
        raise AssertionError('end == rows[-1]')
    return (r, end, p, d, q)

def subsystem(x, a=81, c=65, cap=10000):
    rows, w = ([x], '')
    seen = {x}
    for _ in range(cap):
        if x % 2 == 0:
            x //= 2
            w += 'h'
        elif (a * x + c) % 64 == 0:
            x = (a * x + c) // 64
            w += 'g'
        else:
            return (rows, w, 'exit')
        rows.append(x)
        if x in seen:
            return (rows, w, 'cycle')
        seen.add(x)
    return (rows, w, 'cap')

def controls():
    cycles = [(3, -1, [5, 7, 10]), (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]), (5, 1, [13, 33, 83, 208, 104, 52, 26]), (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    result = []
    for a, e, cyc in cycles:
        w = ''.join((str(x % 2) for x in cyc))
        if not native_replay(cyc[0], w, a, e) == cyc + [cyc[0]]:
            raise AssertionError('native_replay(cyc[0], w, a, e) == cyc + [cyc[0]]')
        rotations = []
        for i, start in enumerate(cyc):
            ww = w[i:] + w[:i]
            p, d, c = native_affine(ww, a, e)
            if not Fraction(c, d - p) == start:
                raise AssertionError('Fraction(c, d - p) == start')
            pp, dd, cc = native_affine(ww)
            r = -cc * pow(pp, -1, dd) % dd
            if r <= 1:
                r += dd
            while True:
                try:
                    path = native_replay(r, ww)
                except AssertionError:
                    r += dd
                    continue
                break
            rotations.append(dict(control_start=start, word=ww, target_affine=[pp, dd, cc], target_center=str(Fraction(cc, dd - pp)), target_source=r, target_end=path[-1]))
        result.append(dict(a=a, e=e, word=w, rotations=rotations))
    return result

def all_words(k):
    for bits in range(1 << k):
        yield ''.join(('g' if bits >> i & 1 else 'h' for i in range(k)))

def rectangle_test():
    out = []
    for a, c in ((81, 65), (81, -65), (625, 203)):
        count = 0
        for k in range(1, 13):
            for w in all_words(k):
                r, y, p, d, q = canonical(w, a, c)
                if not (1 <= r <= d and 1 <= y <= p):
                    raise AssertionError((a, c, w, r, y, p, d))
                for t in (0, 1, 3):
                    if not replay(r + t * d, w, a, c)[-1] == y + t * p:
                        raise AssertionError('replay(r + t * d, w, a, c)[-1] == y + t * p')
                count += 1
        out.append(dict(a=a, c=c, words=count))
    return out

def survivor_test():
    old = cylinder_survivors(36)
    if not len(old) == 109645:
        raise AssertionError('len(old) == 109645')
    words = Counter()
    stats = Counter()
    examples = {}
    for r, m in old:
        source = r or 2 ** m
        x, p, d, c, w = (source, 1, 1, 0, '')
        while d < 2 ** 36:
            if x % 2 == 0:
                x //= 2
                d *= 2
                w += 'h'
            else:
                if not (81 * x + 65) % 64 == 0:
                    raise AssertionError('(81 * x + 65) % 64 == 0')
                x = (81 * x + 65) // 64
                p, c, d = (81 * p, 81 * c + 65 * d, 64 * d)
                w += 'g'
        if not d * x == p * source + c:
            raise AssertionError('d * x == p * source + c')
        rr, yy, pp, dd, qq = canonical(w)
        if not (p, d, c) == (pp, dd, qq):
            raise AssertionError('(p, d, c) == (pp, dd, qq)')
        lift = (source - rr) // d
        if not (source == rr + d * lift and x == yy + p * lift):
            raise AssertionError('source == rr + d * lift and x == yy + p * lift')
        if not (x == yy) == (lift == 0):
            raise AssertionError('(x == yy) == (lift == 0)')
        words[w] += 1
        stats['representatives'] += 1
        stats['canonical' if lift == 0 else 'noncanonical'] += 1
        if source < d and p > 1:
            if not x < p:
                raise AssertionError('x < p')
        if p > d and lift == 0:
            stats['expanding_canonical'] += 1
            if 'expanding_canonical' not in examples:
                examples['expanding_canonical'] = dict(source=source, end=x, word=w, P=p, D=d, C=c)
        if lift and 'noncanonical' not in examples:
            examples['noncanonical'] = dict(source=source, end=x, word=w, P=p, D=d, lift=lift)
    stats['distinct_crossing_words'] = len(words)
    distribution = Counter()
    for w in words:
        distribution[6 * w.count('g') + w.count('h')] += 1
    exact = [0] * 42
    exact[0] = 1
    for b in range(1, 42):
        exact[b] = exact[b - 1] + (exact[b - 6] if b >= 6 else 0)
    return dict(stats=dict(stats), examples=examples, crossing_clock_counts=dict(distribution), exact_boundary_counts={b: exact[b] for b in (12, 18, 24, 30, 36)})

def residue_clock():
    """Try the quotient floor(A_t/81^G) and reconstruct the source quotient."""
    bad = []
    for x0 in range(1, 10000):
        path, w, why = subsystem(x0)
        if not why == 'exit':
            raise AssertionError("why == 'exit'")
        p, d, c = (1, 1, 0)
        previous = x0
        for i, b in enumerate(w):
            if b == 'g':
                p, c, d = (81 * p, 81 * c + 65 * d, 64 * d)
            else:
                d *= 2
            y = path[i + 1]
            q = y // p
            if q >= previous:
                bad.append(dict(source=x0, word=w[:i + 1], edge=[path[i], y], old=previous, new=q))
                break
            previous = q
    return dict(strict_failures=len(bad), first=bad[:5])

def cycle_bound():
    limit = 2 ** 21
    longest = (0, 0, '', 0)
    for x in range(15, limit, 64):
        rows, w, why = subsystem(x)
        if not why == 'exit':
            raise AssertionError("why == 'exit'")
        if w.count('g') > longest[0]:
            longest = (w.count('g'), x, w, rows[-1])
    power, lower, upper = (1, 1, 1)
    for g in range(1, 100000):
        power *= 81
        lower *= limit
        upper *= 81 * limit + 65
        m = power.bit_length()
        if lower << m <= upper:
            return dict(minimum_top=limit, sources_checked=len(range(15, limit, 64)), max_g_record=longest, first_possible_g=g, first_possible_h=m - 6 * g, minimum_clock=m)
    raise AssertionError('no bound found in exact range')

def control_shadow():
    """Exact test of the 110 literal context and all incoming halvings."""

    def enabled(x):
        return x % 8 == 3

    def f(x):
        if not enabled(x):
            raise AssertionError('enabled(x)')
        return (9 * x + 5) // 8

    def rank(x):
        if x % 2 == 0:
            s = v2(x)
            c = x >> s
            return (c if enabled(c) else 0, s)
        if not enabled(x):
            return (0, 0)
        r = v2(x + 5) // 3
        b = 9 ** r * ((x + 5) // 8 ** r) - 5
        s = v2(b)
        c = b >> s
        if not enabled(c):
            return (0, r + s)
        if c < x:
            return (c, r + s)
        return (0, 0)

    def exit_clock(x, phases=2):
        t = 0
        if x % 2 == 0:
            s = v2(x)
            x >>= s
            t += s
        for _ in range(phases):
            if not enabled(x):
                return t
            r = v2(x + 5) // 3
            x = 9 ** r * ((x + 5) // 8 ** r) - 5
            s = v2(x)
            x >>= s
            t += r + s
        return t if not enabled(x) else None

    def patched(x):
        t = exit_clock(x)
        return rank(x) if t is None else (0, t)
    halvings = 0
    paid, failed = (0, [])
    for x in range(2, 100000):
        if x % 2 == 0:
            if not rank(x) > rank(x // 2):
                raise AssertionError((x, rank(x), rank(x // 2)))
            halvings += 1
        elif enabled(x):
            if not native_replay(x, '110')[-1] == f(x):
                raise AssertionError("native_replay(x, '110')[-1] == f(x)")
            if rank(x) > rank(f(x)):
                paid += 1
            else:
                failed.append(dict(source=x, end=f(x), source_rank=rank(x), target_rank=rank(f(x))))
    a, d, c = (9 ** 6, 2 ** 19, 5 * (9 ** 6 - 8 ** 6))
    aa, dd, cc = (a * a, d * d, c * (a + d))
    r = -cc * pow(aa, -1, dd) % dd
    for k in range(64):
        x = r + k * dd
        rows = [x]
        ok = True
        for _ in range(2):
            for _ in range(6):
                if not enabled(x):
                    ok = False
                    break
                x = f(x)
                rows.append(x)
            if not ok or x % 2:
                ok = False
                break
            x //= 2
            rows.append(x)
            if x % 2 == 0:
                ok = False
                break
        if ok and (not enabled(x)):
            source = rows[0]
            if not rank(source) <= rank(rows[1]):
                raise AssertionError('rank(source) <= rank(rows[1])')
            if not exit_clock(source) == 14:
                raise AssertionError('exit_clock(source) == 14')
            if not exit_clock(rows[1]) == 13:
                raise AssertionError('exit_clock(rows[1]) == 13')
            if not all((patched(u) > patched(v) for u, v in zip(rows, rows[1:]))):
                raise AssertionError('all((patched(u) > patched(v) for u, v in zip(rows, rows[1:])))')
            for s in range(1, 21):
                if not exit_clock(2 ** s * source) == 14 + s:
                    raise AssertionError('exit_clock(2 ** s * source) == 14 + s')
                if not patched(2 ** s * source) > patched(2 ** (s - 1) * source):
                    raise AssertionError('patched(2 ** s * source) > patched(2 ** (s - 1) * source)')
            aaa, ddd = (a ** 3, d ** 3)
            ccc = c * (aaa - ddd) // (a - d)
            last0 = ccc * pow(ddd, -1, aaa) % aaa
            last = last0 + aaa * ((1 - last0) * pow(aaa, -1, 8) % 8 + 8)
            triple_source = (ddd * last - ccc) // aaa
            z = triple_source
            for _ in range(3):
                for _ in range(6):
                    if not native_replay(z, '110')[-1] == f(z):
                        raise AssertionError("native_replay(z, '110')[-1] == f(z)")
                    z = f(z)
                if not z % 2 == 0:
                    raise AssertionError('z % 2 == 0')
                z //= 2
                if not z % 2:
                    raise AssertionError('z % 2')
            if not (z == last and (not enabled(z))):
                raise AssertionError('z == last and (not enabled(z))')
            if not exit_clock(triple_source) is None:
                raise AssertionError('exit_clock(triple_source) is None')
            if not patched(triple_source) <= patched(f(triple_source)):
                raise AssertionError('patched(triple_source) <= patched(f(triple_source))')
            return dict(halvings=halvings, paid_g=paid, failed_g=len(failed), finite_failures=failed[:3], repeated_phase=dict(source=source, end=x, states=rows, first_rank=rank(source), next_rank=rank(rows[1]), incoming_rank=rank(2 * source), patched_clocks=[exit_clock(2 * source), exit_clock(source), exit_clock(rows[1])]), repaired_scope_failure=dict(source=triple_source, end=last, before=patched(triple_source), after=patched(f(triple_source))))
    raise AssertionError('repeat witness absent')

def potential_failures():
    witnesses = []
    for x in (15, 79, 1120911, 30593743, 30331599):
        rows, word, why = subsystem(x)
        witnesses.append(dict(source=x, word=word, end=rows[-1], delta_v=v2(17 * rows[-1] + 65) - v2(17 * x + 65), delta_bitlength=rows[-1].bit_length() - x.bit_length()))
    renewals = []
    for k in (1, 2, 4, 8, 16):
        mod = 2 ** (6 * k)
        a = -65 * pow(17, -1, mod) % mod
        if not a:
            a = mod
        renewals.append(dict(k=k, source=2 * a, target=a, old_v=v2(34 * a + 65), new_v=v2(17 * a + 65), delta_length=a.bit_length() - (2 * a).bit_length()))
    return dict(block_endpoints=witnesses, halving_renewals=renewals)

def main():
    result = {}
    for name, fn in (('controls', controls), ('rectangle', rectangle_test), ('survivors', survivor_test), ('quotient_clock', residue_clock), ('cycle_bound', cycle_bound), ('control_shadow', control_shadow), ('potentials', potential_failures)):
        result[name] = fn()
        (HERE.parent / 'output/diagnostics.json').write_text(json.dumps(result, indent=2) + '\n')
        print(name + ': complete', flush=True)
if __name__ == '__main__':
    main()
