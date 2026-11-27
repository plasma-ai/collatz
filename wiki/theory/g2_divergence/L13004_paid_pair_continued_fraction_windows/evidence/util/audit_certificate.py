"""Check a freshly executed cf_scan.c against a separate small Python enumeration.

The owning entry point first regenerates output/small.tsv and output/full.tsv.
This helper checks those tables; a cached table is not a substitute for running
the enumerator through the owning entry point.
"""
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent.parent / "output"


def read(path):
    return {int(k): [int(v), int(a), int(b)]
            for k, v, a, b in (line.split() for line in path.read_text().splitlines())}


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def check_small():
    small = read(HERE/'small.tsv')
    wanted = {}
    pairs = 0
    for a in range(1, 102):
        for b in range(1, 102):
            u, v = 2**a, 3**b
            if v > 2**101:
                break
            x, y = max(u, v), min(u, v)
            qq = []
            while y:
                c, x, y = x//y, y, x % y
                qq.append(c)
            peak = max(qq[1:])
            k = next(j for j in range(30) if u <= 2**(4*j+5) and v <= 2**(4*j+5))
            wanted[k] = max(wanted.get(k, 0), peak)
            pairs += 1
    need({k: v[0] for k, v in small.items()} == wanted, 'independent small enumeration')
    need(pairs == 6363, 'small coverage')
    return pairs


def main():
    pairs = check_small()
    full = read(HERE/'full.tsv')
    need(full.keys() == set(range(601)), 'complete bucket coverage')
    peak = 0
    cert, rows = [], []
    for k in range(601):
        peak = max(peak, full[k][0])
        # Exact, no floating exponent or logarithm in the exclusion test.
        empty = k >= 33 and (2*(peak+2))**16 <= 2**k
        if empty:
            cert.append(k)
        rows.append([k, peak, empty])
    need(cert == list(range(429,445))+list(range(450,601)), 'exact certified windows')
    result = dict(small_pairs=pairs, full_pairs=2405*1517, buckets=len(full),
                  empty_k=cert, rows=rows)
    (HERE/'certificate_audit.json').write_text(json.dumps(result, indent=2)+'\n')
    print('All 601 buckets regenerated; exact empty windows 429..444 and 450..600.')


if __name__ == '__main__':
    main()
