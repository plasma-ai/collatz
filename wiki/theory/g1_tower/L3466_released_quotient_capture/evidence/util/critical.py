from tools import Checker

CHECKER = Checker(quiet=True)


def ck(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


"""First guarded source-row test on the formal critical-multiplier tape."""
import json
from audit import qm, ex, HERE, enc


def source(N):
    out = []
    S = G = j = 0
    while len(out) < N:
        h = (j + 2).bit_length() - 1
        d = 3 + h.bit_length()
        out += [2**G] * d
        S += d
        j += 1
        nextG = (3**S // (j + 1)).bit_length() - 1 - S
        ck(nextG > G, 'nextG > G')
        G = nextG
    return out


def main():
    phi = source(500)
    out = []
    for D, L in [(20, 31), (40, 65), (60, 97), (80, 129)]:
        rows = ex.kernel(phi, D, L)
        vals = [ex.evaluate(r, D) for r in rows]
        rank = qm.matrix(vals).rank() if vals else 0
        if rank != 2:
            out.append(dict(D=D, L=L, rank=rank))
            print('critical', D, L, 'rank', rank, flush=True)
            continue
        q = qm.Quotient(phi, D, L, 1, 3, 3, (1, 0, 3))
        e = q.common_precision
        mod = 2**e
        f = sum((z * pow(2, j, mod) * pow(3, -j, mod) for j, z in enumerate(phi))) % mod
        u, v = ex.gauss([[mod, 0], [f, 1]], q.metric)
        candidates = [
            u,
            v,
            [u[i] + v[i] for i in range(2)],
            [v[i] - u[i] for i in range(2)],
        ]
        records = []
        for k, w in enumerate(candidates):
            records.append(qm.bank_certificate(q, w, f'critical_{D}_{L}_{k}'))
        eligible = [r for r in records if r['root_free']]
        ck(eligible, 'eligible')
        best = max(eligible, key=lambda r: r['gain_ratio'])
        ck(best['gain_ratio'] > 1, "best['gain_ratio'] > 1")
        print(
            'critical best',
            D,
            L,
            'common e',
            e,
            'paid bits',
            best['gain'],
            'primitive',
            best['primitive_bank'],
            flush=True,
        )
        out.append(dict(D=D, L=L, rank=rank, best=best, records=records))
        (HERE / 'critical.json').write_text(
            json.dumps(out, default=enc, indent=1) + '\n'
        )
    ck(
        [row['rank'] for row in out] == [2, 2, 2, 2],
        'all four source images have rank two',
    )
    best_rows = [row['best'] for row in out]
    ck(
        [row['common_contact_precision'] for row in best_rows] == [38, 85, 131, 178],
        'declared common source precisions',
    )
    ck(
        [row['exact_row_precision_before_clearing'] for row in best_rows]
        == [43, 88, 133, 182],
        'declared selected-row precisions',
    )
    ck(
        all(
            row['gain_ratio'] > 2**bits
            for row, bits in zip(best_rows, [19, 38, 60, 88])
        ),
        'exact primitive gain lower bounds',
    )
    ck(
        all(row['root_free'] for cut in out for row in cut['records']),
        'all sixteen candidates have the primitive guard',
    )
    ck(
        len({tuple(row['primitive_bank']) for row in best_rows}) == 4,
        'four distinct primitive directions',
    )
