"""Reproduce a bounded two-affine-register sample query.

The query uses exact bit vectors with a proved no-overflow width. It is a
sample filter, never a universal matrix/cone certificate. A timeout remains
UNKNOWN. Use --bound 6 --timeout 120 --output <scratch-file.json> to repeat
the largest retained query. Allow about 1.5 GiB for the single solver worker.
"""
import argparse
import json
from pathlib import Path
from time import monotonic
import z3

ROOT = Path(__file__).resolve().parents[5]


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def digits(n):
    out = []
    while n:
        out.append(n % 6)
        n //= 6
    return tuple(out)

def target(n, a=3, b=1):
    return (a * n + b) // 2 if n & 1 else n // 2

def solve_sample(bound, timeout):
    asset = ROOT / 'wiki/theory/models_computation/L9490_base_six_cost_census/evidence/assets/four_state_candidate.json'
    seed = json.loads(asset.read_text())['sample_sources']
    samples = sorted(set(seed + [110]))
    longest = max((len(digits(n)) for s in samples for n in (s, target(s))))
    width = ((3 * bound) ** longest).bit_length() + 2
    entry_width = bound.bit_length()
    ss = z3.SolverFor('QF_BV')
    ss.set(timeout=timeout * 1000, random_seed=0, threads=1, max_memory=1536)
    matrices = [[[z3.BitVec(f'm_{d}_{i}_{j}', entry_width) for j in range(3)] for i in range(2)] for d in range(6)]
    for mat in matrices:
        for row in mat:
            for entry in row:
                ss.add(z3.ULE(entry, bound))
    cache = {(): (z3.BitVecVal(0, width), z3.BitVecVal(1, width), z3.BitVecVal(1, width))}

    def vector(word):
        if word not in cache:
            old = vector(word[:-1])
            mat = matrices[word[-1]]
            ident = len(cache)
            vv = [z3.BitVec(f'v_{ident}_{i}', width) for i in range(2)]
            for i in range(2):
                ss.add(vv[i] == sum((z3.ZeroExt(width - entry_width, mat[i][j]) * old[j] for j in range(3))))
            cache[word] = (vv[0], vv[1], z3.BitVecVal(1, width))
        return cache[word]
    for n in samples:
        ss.add(z3.UGE(vector(digits(n))[0], vector(digits(target(n)))[0] + (n & 1)))
    start = monotonic()
    status = ss.check()
    out = dict(bound=bound, timeout_seconds=timeout, result=str(status), seconds=monotonic() - start, samples=samples, encoding='QF_BV with proved no-overflow sample bound', register_bits=width, entry_bits=entry_width, scope='61 literal unit sources; not the universal product')
    if status == z3.sat:
        mod = ss.model()
        ms = [[[mod.eval(x).as_long() for x in row] for row in mat] + [[0, 0, 1]] for mat in matrices]
        out['matrices'] = ms

        def cost(n):
            v = [0, 1, 1]
            for d in digits(n):
                v = [sum((ms[d][i][j] * v[j] for j in range(3))) for i in range(3)]
            return v[0]
        require(all((cost(n) - cost(target(n)) >= n & 1 for n in samples)), 'Exact search replay failed')
        witness = next((n for n in range(2, 100000) if n % 3 and cost(n) - cost(target(n)) < n & 1), None)
        out['literal_separator'] = None if witness is None else dict(source=witness, target=target(witness), difference=cost(witness) - cost(target(witness)))
    elif status == z3.unknown:
        out['reason'] = ss.reason_unknown()
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bound', type=int, default=6)
    parser.add_argument('--timeout', type=int, default=120)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    if args.bound < 1:
        parser.error('--bound must be positive')
    result = solve_sample(args.bound, args.timeout)
    Path(args.output).write_text(json.dumps(result, indent=2)+'\n')
    print(result['result'])


if __name__ == '__main__':
    main()
