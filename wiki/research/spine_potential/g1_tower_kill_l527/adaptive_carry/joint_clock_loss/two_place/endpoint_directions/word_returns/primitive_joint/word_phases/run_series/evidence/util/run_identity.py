"""Exact run-level identity on actual integer orbits, including zero runs."""
from checks import OUT, ROOT, require
from pathlib import Path
import json

def v2(x):
    return (x & -x).bit_length() - 1

def main():
    checks = 0
    zeros = 0
    for X in range(1, 2001):
        x = X
        rs = []
        ms = []
        sig = []
        total = 0
        for j in range(9):
            r = v2(x + 1)
            m = x + 1 >> r
            rs.append(r)
            ms.append(m)
            total += r
            sig.append(total)
            zeros += r == 0
            if j:
                require((1 << r + 1) * m == 3 ** rs[-2] * ms[-2] + 1, 'run_identity: (1 << r + 1) * m == 3 ** rs[-2] * ms[-2] + 1')
                rhs = 3 ** sig[j - 1] * (X + 1) + sum(((1 << l + sig[l]) * 3 ** (sig[j - 1] - sig[l]) for l in range(j)))
                require((1 << j + sig[j]) * m == rhs, 'run_identity: (1 << j + sig[j]) * m == rhs')
                checks += 1
            exit_value = 3 ** r * m - 1
            require(exit_value % 2 == 0, 'run_identity: exit_value % 2 == 0')
            x = exit_value // 2
    out = {'positive_sources': 2000, 'full_prefix_identities': checks, 'zero_runs_seen': zeros, 'seed_seven': 2 ** 2 * 7 == 3 ** 3 + 1, 'negative_toll': 2 ** 3 == 3 ** 2 - 1, 'multiplier_five': 2 ** 5 == 5 ** 2 + 7}
    require(all((out[k] for k in ('seed_seven', 'negative_toll', 'multiplier_five'))), "run_identity: all((out[k] for k in ('seed_seven', 'negative_toll', 'multiplier_five')))")
    print(json.dumps(out))
    (OUT / 'run_identity.json').write_text(json.dumps(out, indent=1))
if __name__ == '__main__':
    main()
