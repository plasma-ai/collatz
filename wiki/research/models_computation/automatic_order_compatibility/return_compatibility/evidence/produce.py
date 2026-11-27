"""Discover sparse tuples on the exact native/composed input packets.

Outputs go only to evidence/output. A SAT result is decoded and checked by
ordinary integer evaluation. UNKNOWN is preserved as unresolved. A finite
fit is not an all-input certificate. Requires z3 and the kissat executable.
"""
import argparse
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
import z3  # noqa: E402
from arithmetic import MODEL_HOME, OUTPUT, SOURCES, T, evaluate, load, require  # noqa: E402
from thresholds import encode  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--active', type=int, choices=(2, 3), default=3)
    parser.add_argument('--packet', choices=('units', 'compositions', 'raw_compositions', 'literal'), default='compositions')
    parser.add_argument('--mode', choices=('first', 'second', 'both'), default='both')
    parser.add_argument('--seconds', type=int, default=45)
    args = parser.parse_args()
    require(args.seconds > 0, 'positive time bound')
    sources = json.loads((MODEL_HOME / 'literal_packet_sources.json').read_text()) if args.packet == 'literal' else SOURCES
    successors = {n: T(n) for n in sources}
    if args.packet in ('compositions', 'raw_compositions'):
        asset = 'unit_composition_paths.json' if args.packet == 'compositions' else 'composition_paths.json'
        for path in load(asset):
            require(path[0] not in successors, 'no overwritten native edge')
            successors[path[0]] = path[-1]
    if args.packet != 'raw_compositions':
        require(all(n % 3 and m % 3 for n, m in successors.items()), 'unit-domain construction')
    sources = sorted(successors)
    cnf, params, names = encode(sources, args.mode, active=args.active, successors=successors)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    path = OUTPUT / 'construction.cnf'
    path.write_text(cnf)
    run = subprocess.run(['kissat', '-q', '--time=' + str(args.seconds), str(path)],
                         capture_output=True, text=True, timeout=args.seconds + 15, check=False)
    (OUTPUT / 'construction_solver.txt').write_text(run.stdout + run.stderr)
    result = dict(active_states=args.active, packet=args.packet, mode=args.mode,
                  edges=list(successors.items()), returncode=run.returncode,
                  verdict={10: 'sat', 20: 'unsat'}.get(run.returncode, 'unknown'))
    if run.returncode == 10:
        true = {int(x) for line in run.stdout.splitlines() if line.startswith('v ')
                for x in line.split()[1:] if int(x) > 0}
        bools = {}
        for line in cnf.splitlines():
            if line.startswith('c '):
                _, index, name = line.split()
                bools[name] = int(index) in true
        values = {vs[0][:-2]: next((i for i, v in enumerate(vs) if bools[v]), -1) for vs in names}

        def decode(x):
            if isinstance(x, (tuple, list)):
                if len(x) == 5 and all(isinstance(v, z3.BoolRef) for v in x):
                    return values[str(x[0])[:-2]]
                return [decode(v) for v in x]
            raise ValueError('unexpected parameter leaf')

        ps = decode(params)
        rank = lambda n: tuple(evaluate(p, n) for p in ps)
        for n in sources:
            a, b = rank(n), rank(successors[n])
            require(a >= b if args.mode == 'first' else a > b, 'decoded ordinary-integer payment')
        result['parameters'] = ps
        result['scores'] = [[n, successors[n], rank(n), rank(successors[n])] for n in sources]
    (OUTPUT / 'construction.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({k: v for k, v in result.items() if k not in ('parameters', 'scores', 'edges')}))


if __name__ == '__main__':
    main()
