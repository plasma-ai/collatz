"""Exact finite evidence for pointwise returns and formal completion limits.

Full/default and --quick: all edge domains (R,W)=(1,1),(3,4),(7,8)
for positive three, signed three and positive five; exact block identities;
critical tape through 10000; rational products and 39800 spacing checks;
all odd n<=200000, odd |c|<=7 and 2<(n-c)/2<n until either orbit reaches
1 or 2. Integer/Fraction arithmetic and guarded NumPy int64; requires tools,
NumPy, local util/ and assets/fixtures.json. Usually under ten seconds,
under 1 GiB. Run uv run --no-sync python -O with this path from the root.
The accompanying proofs supply infinite scope, not extrapolated tests.
Optional --outdir writes disposable products; no cached result is consumed.
"""
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def need(condition, message):
    if not condition:
        raise ArithmeticError(message)


def load(name):
    key = 'pointwise_return_' + name
    if key not in sys.modules:
        spec = spec_from_file_location(key, HERE / 'util' / (name + '.py'))
        need(spec is not None and spec.loader is not None, 'missing local helper')
        module = module_from_spec(spec)
        sys.modules[key] = module
        spec.loader.exec_module(module)
    return sys.modules[key]


def fixtures():
    return json.loads((HERE / 'assets/fixtures.json').read_text())


def forbidden_factors():
    parser, data = load('parse'), fixtures()
    rows = []
    for q, b in data['maps']:
        for radius, width in data['graph_domains']:
            factor = '0' * (2 * width + radius.bit_length()) + '1' * width
            rows.append(parser.graph_test(radius, width, q, b, factor))
    row = parser.graph_test(forbidden=data['shorter_factor'])
    need(row['edges'] == data['shorter_edges'], 'full shorter-factor edge count')
    return dict(general=rows, shorter=row)


def completion_blocks():
    parser = load('parse')
    rows = []
    for u, v, c, length, odd, cu, cv, mismatches in fixtures()['blocks']:
        row = parser.return_row(u, v, c)
        need([row[k] for k in ('L','A','Cu','Cv','mismatches')] ==
             [length,odd,cu,cv,mismatches], 'exact block data')
        rows.append(row)
    need(parser.literal(-7,'101') == -7, 'literal negative input cycle')
    need(parser.literal(-10,'011') == -10, 'literal negative output cycle')
    a, ap = '110', '110'
    b, bp = '11001110110', '11101110010'
    for choices in ('01011001', '11111111', '00000000'):
        u = ''.join(a+b if bit == '0' else b+b for bit in choices)
        v = ''.join(ap+bp if bit == '0' else bp+bp for bit in choices)
        parser.return_row(u,v,5)
        need(11*sum(x != y for x,y in zip(u,v)) >= len(u), 'dense disagreement')
        need('1111' not in u and '1111' not in v, 'dense full block runs')
    u = ''.join(b+a*(2**k) for k in range(8))
    v = ''.join(bp+ap*(2**k) for k in range(8))
    parser.return_row(u,v,5)
    need(sum(x != y for x,y in zip(u,v)) == 16, 'sparse mismatch count')
    need('1111' not in u and '1111' not in v, 'sparse full block runs')
    return rows


def reciprocal_products():
    result = load('reciprocal').run()
    need(result == fixtures()['reciprocal'], 'rational products and packing examples')
    parser = load('parse')
    need(parser.literal(7,'111010') == 10, 'actual exceptional input word')
    need(parser.literal(3,'110001') == 2, 'actual exceptional output word')
    return result


def finite_exception_census():
    expected = fixtures()['census']
    result = load('census').run(expected['limit'], expected['radius'])
    need(result == expected, 'complete finite exceptional-return domain')
    return result


JOBS = dict(forbidden_factors=forbidden_factors,
            completion_blocks=completion_blocks,
            critical_tape=lambda:load('critical').run(),
            reciprocal_products=reciprocal_products,
            finite_exception_census=finite_exception_census)


def run(outdir=None, parts=None):
    checker = Checker()
    for name in (JOBS if parts is None else parts):
        try:
            result = JOBS[name]()
            if outdir is not None:
                outdir.mkdir(parents=True, exist_ok=True)
                (outdir / (name + '.json')).write_text(json.dumps(result, indent=2)+'\n')
        except Exception as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


def main():
    parser = evidence_parser(__doc__ or '')
    parser.add_argument('--outdir', type=Path)
    args = parser.parse_args()
    return run(args.outdir)


if __name__ == '__main__':
    raise SystemExit(main())
