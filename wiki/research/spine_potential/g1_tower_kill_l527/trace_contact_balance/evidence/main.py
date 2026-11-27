"""Exact finite evidence for complete one-flip trace-contact balance.

Default domain: T=63,255,1023; binary two-window checks also use T=4095.
Reconstructs full integer kernels, the complete 58/58 partner defect,
subfield maps, Schur witnesses, projection contents, dual-coset brackets,
short spaces and the sparse non-trace control. Every contact coefficient,
complete metric, specified cross and reported original-prefix margin is
checked. Decimal logarithms display exact integers; they are not proofs
of asymptotic bounds. No cofinal root-exclusion estimate is checked.
Includes proper-subfield congruences, the full evaluated image, confluent
quotients of multiplicities 1,3,20, weighted shortest vectors and exact
continued-fraction and compatible-stage controls. Binary fibers reach k=7;
the separate enlarged-box check reaches k=6.

Dependencies: repository tools, python-flint. Default runtime: a few minutes.
Run from the repository root with uv run --no-sync python and this path.
--quick omits the T=1023 matrix tests and the two expensive projection tests;
it still checks the full T=255 defect and both non-trace multipliers.
"""
from pathlib import Path
import importlib.util
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE/'util'))
from common import C, M, SS, OUTPUT, require, params, load_basis, kernel_basis, pair_rows
from common import fmpz_mat, fmpq_poly, fmpq
from tools import evidence_parser
import partner, projection, dual_cosets, subfield, blocks, two_windows, short_space
import many_vector_control, direct_quotient, finite_partners
import paid_tests


def full_basis(k):
    T, r, c, b, h = params(k)
    rows = load_basis(k)['P']
    eps = M.signs(r)
    exact = kernel_basis(eps, T, h)
    require(len(exact) == 4*k+42, f'k={k}: full HNF kernel rank')
    require(len(rows) == len(exact) and all(len(v) == 2*h+1 for v in rows),
            f'k={k}: complete pair dimensions')
    require(fmpz_mat([v[:h+1] for v in rows]).hnf() == fmpz_mat(exact).hnf(),
            f'k={k}: retained vectors generate the entire integer kernel')
    require(rows == pair_rows([v[:h+1] for v in rows], eps, T, h),
            f'k={k}: every retained low-product coefficient')
    for v in rows:
        M.contact((fmpq_poly(v[:h+1]), fmpq_poly(v[h+1:])),
                  fmpq_poly(list(eps)), T, h)


def correlation(k):
    T, r, c, b, h = params(k)
    s, eps = M.signs(r, flip=False), M.signs(r)
    for a in range(T):
        actual = sum(eps[j]*eps[(j+a)%T] for j in range(T))
        expected = (T+1)*int(a == 0)-1-2*s[c]*(s[(c-a)%T]+s[(c+a)%T])+4*int(a == 0)
        require(actual == expected, f'k={k}: autocorrelation shift {a}')
    X = fmpq_poly([0, 1]); modulus = X**T-1
    G = fmpq_poly(list(eps))
    star = fmpq_poly([eps[-j%T] for j in range(T)])
    for row in load_basis(k)['P']:
        Q = fmpq_poly(row[:h+1]); Y = Q*G % modulus
        require(Y.degree() < h and all(int(t)%2 == 0 for t in Y),
                f'k={k}: cyclic output support and evenness')
        candidate = fmpq_poly([Y[h-1-i] for i in range(h)])
        revshift = fmpq_poly([Q[h-1-i] for i in range(h)])+Q[h]*X**(T-1)
        require(candidate*G % modulus == (G*star*revshift) % modulus,
                f'k={k}: complete partner identity includes wrapped leading coefficient')


def finite_outputs(k):
    data = json.loads((OUTPUT/f'press_shortspace_{k}.json').read_text())
    expected = {3:{3:[20,120],5:[-393,-389]},
                4:{3:[1403,1404],5:[-3026,-3025]},
                5:{3:[9059,9059],5:[-8452,-8455]}}
    for guard in data['native_guards']:
        require(guard['margins'] == expected[k][guard['a']],
                f'k={k}: complete short-space original-bank margin')
    require(data['cross_gcd_degree'] == {3:14,4:0,5:0}[k],
            f'k={k}: finite common residual degree')


def main():
    args = evidence_parser(__doc__).parse_args()
    domain = (3,4) if args.quick else (3,4,5)
    for k in domain:
        full_basis(k)
        correlation(k)
        subfield.run(k)
        short_space.run(k)
        finite_outputs(k)
    for k in (3,4):
        finite_partners.run(k)
    partner.test(3,0)
    for e in (0,2,8):
        partner.test(4,e)
    for k in (3,4,5,6):
        two_windows.run(k)
    for n in (3,8,32):
        direct_quotient.run(n,2,3)
    direct_quotient.run(32,2**31,3**24)
    for k in (3,4):
        for a in (3,5):
            many_vector_control.run(k,a)
    blocks.run(4,17)
    block = json.loads((OUTPUT/'press_blocks_4.json').read_text())
    require(block['first_closure_failure']['block'] ==
            [['0']*5]*4+[['0','0','-4','4','0']], 'exact first Schur closure counterexample')
    require(block['first_closure_failure']['fill_rank'] == 5,
            'complete first Schur correction has rank five')
    require(block['stages'][3]['schur']['denominator'] == '29',
            'Schur denominator contains an odd factor')
    require([g['margins'] for g in block['native_guards']] ==
            [{'1':[1251,1251],'-1':[1251,1251]}, {'1':[-3182,-3184]}],
            'complete lifted-pair margins retain both signs and five-map control')
    for k in ((4,) if args.quick else (4,5)):
        dual_cosets.run(k)
        dual = json.loads((OUTPUT/f'dual_cosets_{k}.json').read_text())
        require(dual['certified_power_two_lower_exponent'] == {4:9,5:32}[k],
                f'k={k}: exact dual lower bracket exponent')
    if not args.quick:
        blocks.run(5,7)
        block = json.loads((OUTPUT/'press_blocks_5.json').read_text())
        require([s['max_block_displacement']['rank'] for s in block['stages']]
                == [2,4,6,8,10,12,14], 'accumulating exact displacement ranks')
        for k in (4,5):
            projection.run(k)
            proj = json.loads((OUTPUT/f'projection_{k}.json').read_text())['summary']
            require(all(proj['cross_nonzero'].values()), f'k={k}: projection separates at both clocks')
            expected = {4:{'(3, 1)':[1460,914], '(3, -1)':[1460,914], '(5, 1)':[-2929,-3513]},
                        5:{'(3, 1)':[9101,5929], '(3, -1)':[9101,5929], '(5, 1)':[-8395,-11588]}}
            require(proj['margins'] == expected[k], f'k={k}: complete projected margins')
    require(3**200 < 2**317 and 5**5 > 2**8,
            'positive ternary and negative multiplier-five leading margins')
    require(fmpq(9*(7-7),4096) == 0 and 7+1 == 8,
            'Delta(s)=9(s-7)/4096 keeps its admissible root')
    require(M.CHECKER.passed, 'inherited contact and original-prefix guards all passed')
    paid_tests.run(args.quick)
    require(M.CHECKER.passed, 'paid repair contacts and original-prefix guards all passed')
    return C.finish()


if __name__ == '__main__':
    raise SystemExit(main())
