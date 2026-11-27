"""Replay the actual signed least-residue carries, using bit masks."""
from .common import ASSETS, OUTPUT, require
import json
from pathlib import Path
from .floor_cycles import cycle, floors
HERE = Path(__file__).resolve().parent

def residue_carries(e):
    q = 1
    n = 0
    for v in e:
        n = 3 * n + q
        q <<= v
    E = sum(e)
    d = q - 3 ** len(e)
    M = 2 * q * q
    mask = q - 1
    u = n * pow(d, -1, M) & M - 1
    rho0 = u & mask
    previous = rho0
    counts = {}
    negative = []
    for i, v in enumerate(e):
        require(3 * u + 1 & (1 << v) - 1 == 0, 'failed exact check: 3 * u + 1 & (1 << v) - 1 == 0')
        u = 3 * u + 1 >> v
        rho = u & mask
        a = (rho << v) - 3 * previous - 1
        require(a & mask == 0, 'failed exact check: a & mask == 0')
        m = a >> E
        counts[m] = counts.get(m, 0) + 1
        if m < 0 and len(negative) < 3:
            negative.append(i)
        previous = rho
    require(previous == rho0, 'failed exact check: previous == rho0')
    return dict(counts=counts, negative_phases=negative)

def main():
    vals, e = cycle(217, 3, 59)
    a, _ = floors(e, 3, 59, mode='valuation', cutoff=1)
    require(a['z'] == vals and (not any(a['losses'])), "failed exact check: a['z'] == vals and (not any(a['losses']))")
    print('OFFSET59', vals, e, flush=True)
    k, E = (47468, 75235)
    r = [int(i in {1, 5, 6, 11}) for i in range(k)]
    e = [(E * (i + 1) + k - 1) // k - (E * i + k - 1) // k + r[(i + 1) % k] - r[i] for i in range(k)]
    result = dict(small=residue_carries([1, 1, 3]), critical=residue_carries(e))
    require(result['small']['counts'] == {-1:1,0:1,3:1}, 'signed small carry counterexample')
    require(result['critical']['counts'] == {-2:5565,-1:11056,0:13720,1:10244,2:4615,3:2267,4:1},
            'signed critical carries through the actual closed word')
    (OUTPUT / 'least_residues.json').write_text(json.dumps(result, indent=2) + '\n')
    print('RESIDUES', result, flush=True)
if __name__ == '__main__':
    main()
