"""Complete-root bounded-run counterfamily for the unconditional finite collision rate."""
from checks import require as evidence_check

def main():
    import sys, json, math
    from pathlib import Path
    import fixtures as f

    def db(n):
        a = [0] * (2 * n)
        w = []

        def rec(t, period):
            if t > n:
                if n % period == 0:
                    w.extend(a[1:period + 1])
            else:
                a[t] = a[t - period]
                rec(t + 1, period)
                for v in range(a[t - period] + 1, 2):
                    a[t] = v
                    rec(t + 1, t)
        rec(1, 1)
        return w + w[:n - 1]
    evidence_check(243 ** 40 < 2 ** 317, '243 ** 40 < 2 ** 317')
    rows = []
    for n in (8, 12, 14):
        base = db(n)
        evidence_check(len(base) == 2 ** n + n - 1, 'len(base) == 2 ** n + n - 1')
        evidence_check(len({tuple(base[i:i + n]) for i in range(len(base) - n + 1)}) == 2 ** n, 'len({tuple(base[i:i + n]) for i in range(len(base) - n + 1)}) == 2 ** n')
        w = [z for e in base for z in (e, 1 - e)]
        B = len(w)
        evidence_check(not any((w[i] == w[i + 1] == w[i + 2] for i in range(B - 2))), 'not any((w[i] == w[i + 1] == w[i + 2] for i in range(B - 2)))')
        repeat_cutoff = 2 * n + 2
        evidence_check(len({tuple(w[i:i + repeat_cutoff]) for i in range(B - repeat_cutoff + 1)}) == B - repeat_cutoff + 1, 'len({tuple(w[i:i + repeat_cutoff]) for i in range(B - repeat_cutoff + 1)}) == B - repeat_cutoff + 1')
        ds = [9 - e for e in w]
        A = 0
        qp = 1
        for d in ds:
            A = 243 * A + d * qp
            qp *= 128
        s = A * pow(pow(243, B, qp), -1, qp) % qp
        if s == 0:
            s = qp
        while f.pred(s)[0] is not None:
            s += qp
        ts, actual = f.chain(s, B)
        evidence_check(actual == ds and f.native_ok(s, ds), 'actual == ds and f.native_ok(s, ds)')
        evidence_check(f.pred(s)[0] is None, 'f.pred(s)[0] is None')
        evidence_check(f.history(ts[-1]) == (B, sum((a != b for a, b in zip(ds, ds[1:]))), s), 'f.history(ts[-1]) == (B, sum((a != b for a, b in zip(ds, ds[1:]))), s)')
        rr = sum((a != b for a, b in zip(ds, ds[1:])))
        gap40 = 43 * B - 42 * rr - 280 * (2 * n + 1)
        evidence_check(gap40 > 0, 'gap40 > 0')
        rows.append(dict(n=n, B=B, run_cap=2, r=rr, root_bits=s.bit_length(), endpoint_bits=ts[-1].bit_length(), Rstar=f.Rstar(ts[-1]), best_collision_leverage_upper=7 * (2 * n + 1), target_minus_that_upper_lower_numerator_over40=gap40, source_over_modulus=s // qp, word_prefix=''.join(map(str, w[:64]))))
    return rows
