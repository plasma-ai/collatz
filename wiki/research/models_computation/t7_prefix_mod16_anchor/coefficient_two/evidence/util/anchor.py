"""One bounded interpretation instance: T7, prefix mod 16, top-affine arctic d=2, c=0..2.

No solver is invoked. generate writes DIMACS and the entry-variable map.
decode checks a complete SAT assignment against the DIMACS and, separately,
against exact max-plus matrix arithmetic. null denotes minus infinity.
"""
import argparse
import json
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'evidence' / 'util'))
import arctic_core as ac
import check
import srs

def system():
    result = srs.label_system(srs.system('TOdd8', drop=('tttR',)), 16)
    if not {g: len(r) for g, r in result.items()} == {'D': 64, 'A': 96, 'B': 3}:
        raise ValueError("Failed condition: {g: len(r) for g, r in result.items()} == {'D': 64, 'A': 96, 'B': 3}")
    return result

def generate(out):
    out.mkdir(parents=True, exist_ok=False)
    cnf = ac.CNF(out / 'anchor.cnf.body')
    groups = system()
    rules = [r for g in ('A', 'B', 'D') for r in groups[g]]
    syms = srs.alphabet(groups)
    matrices = {}
    entries = []
    for symbol in syms:
        matrix = [[ac.a_var(cnf, 0, 2) for _ in range(3)] for _ in range(2)]
        matrix.append([ac.a_neginf(), ac.a_neginf(), ac.a_const(cnf, 0)])
        matrices[symbol] = matrix
        cnf.add([matrix[0][0].at(cnf, 0), matrix[0][2].at(cnf, 0)])
        entries.append({'symbol': symbol, 'ge': [[[matrix[i][j].ge[k] for k in range(3)] for j in range(3)] for i in range(2)]})
    cache = {}

    def product(word):
        if word not in cache:
            cache[word] = matrices[word[0]] if len(word) == 1 else ac.mat_mul(cnf, product(word[:-1]), matrices[word[-1]])
        return cache[word]
    for left, right in rules:
        a, b = (product(left), product(right))
        for i in range(2):
            for j in range(3):
                ac.a_ge(cnf, a[i][j], b[i][j])
    for left, right in groups['B']:
        a, b = (product(left), product(right))
        for j in range(3):
            ac.a_gg(cnf, a[0][j], b[0][j])
    cnf.finish(out / 'anchor.cnf')
    manifest = {'format': 'yah413-anchor-v1', 'system': 'T7', 'label_modulus': 16, 'dimension': 2, 'homogeneous_dimension': 3, 'coefficients': [None, 0, 1, 2], 'rules': groups, 'variable_count': cnf.n, 'clause_count': cnf.nclauses, 'symbols': len(syms), 'entries': entries, 'side_constraints': ['every homogeneous last row is (-infinity,-infinity,0)', 'M00 >= 0 OR absolute component v0 >= 0 for every symbol', 'all 163 rules weak entrywise on rows 0,1 and columns 0,1,2', 'all 3 B rules strict entrywise on row 0, all 3 columns', 'strict means x>y or x=y=-infinity', 'no reversal, selectors, symmetry breaking, or further constraints']}
    (out / 'anchor.json').write_text(json.dumps(manifest, indent=2) + '\n')
    print(json.dumps({k: manifest[k] for k in ('format', 'variable_count', 'clause_count', 'symbols')}))

def read_model(path, number):
    model = {}
    status = None
    for line in path.read_text().splitlines():
        if line.startswith('s '):
            status = line.strip()
        if line.startswith('v '):
            for word in line[2:].split():
                value = int(word)
                if value == 0:
                    continue
                if not abs(value) <= number:
                    raise ValueError('Failed condition: abs(value) <= number')
                if not (abs(value) not in model or model[abs(value)] == (value > 0)):
                    raise ValueError('Failed condition: abs(value) not in model or model[abs(value)] == (value > 0)')
                model[abs(value)] = value > 0
    if not status == 's SATISFIABLE':
        raise ValueError('not a SAT model')
    if not set(model) == set(range(1, number + 1)):
        raise ValueError('partial SAT assignment')
    if not model[1]:
        raise ValueError('constant variable 1 must be true')
    return model

def decode(out, answer):
    manifest = json.loads((out / 'anchor.json').read_text())
    model = read_model(answer, manifest['variable_count'])
    count = 0
    with (out / 'anchor.cnf').open() as stream:
        for line in stream:
            if line.startswith(('c', 'p')):
                continue
            literals = list(map(int, line.split()))
            if not literals[-1] == 0:
                raise ValueError('Failed condition: literals[-1] == 0')
            if not any((model[abs(v)] == (v > 0) for v in literals[:-1])):
                raise ValueError(count)
            count += 1
    if not count == manifest['clause_count']:
        raise ValueError("Failed condition: count == manifest['clause_count']")
    interp = {}
    for item in manifest['entries']:
        matrix = []
        for row in item['ge']:
            decoded = []
            for thresholds in row:
                values = [model[v] for v in thresholds]
                if not values == sorted(values, reverse=True):
                    raise ValueError('Failed condition: values == sorted(values, reverse=True)')
                decoded.append(sum(values) - 1 if values[0] else None)
            matrix.append(decoded)
        matrix.append([None, None, 0])
        interp[tuple(item['symbol'])] = matrix
    groups = system()
    ok, done = check.check_arctic(interp, [r for rr in groups.values() for r in rr], groups['B'], 'top')
    if not (ok and len(done) == 3):
        raise ValueError((ok, done))
    witness = [{'symbol': key, 'matrix': matrix} for key, matrix in interp.items()]
    (out / 'sat-witness.json').write_text(json.dumps(witness, indent=2) + '\n')
    print('VALID SAT WITNESS: all 163 rules weak; all 3 B rules strict.')
    print('The witness satisfies this finite interpretation instance.')
if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    gen = sub.add_parser('generate')
    gen.add_argument('output', type=Path)
    dec = sub.add_parser('decode')
    dec.add_argument('output', type=Path)
    dec.add_argument('answer', type=Path)
    args = parser.parse_args()
    if args.action == 'generate':
        generate(args.output)
    else:
        decode(args.output, args.answer)
