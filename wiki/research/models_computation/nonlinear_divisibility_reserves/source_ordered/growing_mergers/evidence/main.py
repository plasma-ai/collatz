"""Check the declared shadow, growing-head and interleaved-merger evidence.

Run from the repository root:
  uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/source_ordered/growing_mergers/evidence/main.py

Default and --quick check the same complete declared scope: 2673 shadow
pairs from sources 2..4096, ten finite seed bounds, the 22-seed splicing
test, 106 loop guards, 74 paired guards, six joint sources, 1531 retained
descent certificates in two collections, source-derived incoming-run
tests, three phase counterexamples and four signed/quinary cycles.
All arithmetic uses Python integers and Fraction. Expected runtime is
under one minute with under 512 MiB memory. The held base below 2^25 is
an explicit dependency of certificate induction, not recomputed here.
No finite check proves universal coverage. All checks survive python -O.
Inputs resolve relative to this file; outputs are ignored and disposable.
"""

from pathlib import Path
import json

import arithmetic as ar
import heads
import incoming
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
require = ar.require


def check_merger(row, n=None):
    n = row.get('n') if n is None else n
    a = row['head']
    require(1 < a < n and a % 3 and n % 3, 'original unit source comparison')
    incoming_word = row.get('incoming_word', row.get('word'))
    y = ar.replay(n, row['forward_word'], row['endpoint'])
    ar.replay(a, incoming_word, y)
    require(len(row['forward_word']) <= 2*n.bit_length()**2, 'original source clock')


def check_certificates(rows, starts, count, steps):
    require(len(rows) == count and sum(len(r['word']) for r in rows) == steps,
            'declared certificate domain')
    certs = {}
    for r in sorted(rows, key=lambda z: z['source']):
        n, y, word = r['source'], r['endpoint'], r['word']
        require(n >= 2**25 and n % 3 and 1 <= y < n and y % 3,
                'certificate unit/size domain')
        require(n not in certs and 1 <= len(word) <= 2*n.bit_length()**2,
                'unique certificate within original window')
        x = n
        for bit in word:
            require(x >= n and x % 2 == int(bit), 'first-descent prefix')
            x = ar.step(x)
        require(x == y, 'certificate endpoint')
        require(y < 2**25 or y in certs, 'earlier certified endpoint')
        certs[n] = r
    for n in starts:
        while n >= 2**25:
            require(n in certs, 'declared head has a complete descent chain')
            n = certs[n]['endpoint']


def domains(data):
    require([len(data[k]) for k in ('loop_domains','sharp_domains','paired_domains',
                                   'first_turn','next_odd_creation')]
            == [56,50,74,36,24], 'declared guard input counts')
    for key in ('loop_domains','sharp_domains','paired_domains','first_turn'):
        require(len({row['n'] for row in data[key]}) == len(data[key]),
                'distinct declared sources in each guard collection')
    require([(r['J'],r['next_J']) for r in data['next_odd_creation']]
            == [(j,k) for j in (2,3,7,31) for k in (1,2,3,8,31,127)],
            'declared joint creation domain')
    require([r['D'] for r in data['residual_family']]
            == [1,5,9,13,17,21,33,41,45,65,129,257],
            'declared power residual domain')
    for row in data['loop_domains'] + data['sharp_domains']:
        n, d = row['n'], row['D']
        u = (n-1)//3**d
        require(ar.vp(n-1,3) == d, 'exact ternary depth')
        rho = 1
        while 3**(d+rho) <= 2**(2*d+rho):
            rho += 1
        require(ar.vp(4**d*u+2,3) >= rho+1, 'joint nonlinear guard')
        a,p = heads.root(1+4**d*u)
        require(a == row['head'] and p == row['p'] and p >= rho and 1<a<n,
                'guarded smaller head')
        ar.replay(a, '1'*p+'10'*d, n)
    for row in data['paired_domains']:
        j,u,n,a = row['J'],row['u'],row['n'],row['head']
        bits = row['family']
        require(n == 2**j*u-1 and u % 2 and j >= 2 and 4*a == 3*n-1,
                'same original quarter partner')
        residue = 185 if bits == 6 else 2265
        require(bits in (6,12) and 3**(j-1)*u % 2**(bits+2) == residue,
                'literal paired residue')
        check_merger(row)
        expected = ((3**(j+2)*u+125)//256 if bits == 6
                    else (3**(j+7)*u+65159)//16384)
        require(row['endpoint'] == expected, 'symbolic endpoint specialization')
    for family in data['paired_families']:
        a,c,q = ar.affine(family['lower'])
        p,d,v = ar.affine(family['upper'])
        require(6*p*q == a*v and (p+d)*q == c*v, 'paired affine identity')
        ar.replay(6*family['w0']+1, family['upper'],
                  ar.replay(family['w0'],family['lower']))
    for row in data['first_turn']:
        check_merger(row)
        require(row['E'] == 3**row['J']*row['u']-1 and row['E'] % 4 == 0,
                'first-turn guard')
    for row in data['next_odd_creation']:
        n,j,k = row['n'],row['J'],row['next_J']
        y = ar.replay(n, '1'*j+'0', row['endpoint'])
        require(n % 3 and ar.vp(n+1,2) == j and ar.vp(y+1,2) == k and y>n,
                'joint outgoing odd-run creation')
    for row in data['residual_family']:
        d,n,v = row['D'],row['n'],row['v']
        require(d % 4 == 1 and n == 2*3**d+1, 'power source')
        ar.replay(n,'1110',v)
        a,p = heads.root(1+4*((v-1)//3))
        require(a == n and p == 2 and heads.head(v)[0] == n, 'unpaid loop equality')
        x = n
        for _ in range(6):
            require(heads.head(x)[0] >= n, 'six unpaid initial endpoints')
            x = ar.step(x)
    for row in data['additive_transfer']:
        h,w,v = row['h'],row['w'],row['v']
        require(h % 6 == 5 and w % 3 == 2 and v == 6*w+1 == 2**h-1,
                'bounded-credit native family')
        require(len(ar.trajectory(w)) == h-1, 'small partner stopping time')
        ar.replay(v,'1'*h,3**h-1)
        require(row['difference_lower'] == 1+(3**h-2).bit_length(),
                'finite-prefix stopping lower bound')


def decoders(data):
    require(incoming.small_oracle() == 370, 'complete two-run independent oracle')
    require(incoming.oracle() == 408, 'recursive independent forward oracle')
    require(len(data['two_run_fixed']) == 15 and len(data['two_run_moving']) == 15,
            'complete declared two-run input set')
    require([r['D'] for r in data['three_run_fixed']] == [1,5,13,17,45],
            'declared three-run fixed endpoints')
    for row in data['two_run_fixed']:
        require(incoming.two_run_head(row['endpoint'],row['n']) is None,
                'complete two-run absence at fixed endpoint')
    for row in data['three_run_fixed']:
        require(incoming.three_run_head(row['endpoint'],row['n']) is None,
                'complete three-run absence at fixed endpoint')
    for row in data['two_run_moving']:
        hit = row['new']
        n,y = hit['n'],hit['n']
        for j in range(hit['j']+1):
            got = incoming.two_run_head(y,n)
            require((got is not None) == (j == hit['j']), 'first complete two-run meeting')
            if got is not None:
                require(got['head'] == hit['head'], 'minimum two-run head')
            y = ar.step(y)
        check_merger(hit)
    for row in data['three_run_joint']:
        n,j0,hit = row['n'],row['J']+1,row['new']
        y = n
        for j in range(hit['j']+1):
            if j >= j0:
                require((incoming.three_run_head(y,n) is not None) == (j == hit['j']),
                        'three-run meeting after initial odd run')
            y = ar.step(y)
        check_merger(hit,n)
    hit = data['four_run_source']
    n,y = hit['n'],hit['n']
    for j in range(hit['j']+1):
        if j >= 16:
            require((incoming.incoming(y,n,4) is not None) == (j == hit['j']),
                    'four-run absence before step 50 after initial run')
        y = ar.step(y)
    check_merger(hit)
    for n,y in ((7,13),(487,823)):
        for a in range(1,n):
            if a % 3 == 0:
                continue
            x = a
            for bit in ar.trajectory(a):
                require(x != y, 'no smaller unit owns the fixed endpoint')
                x = ar.step(x)
            require(x != y, 'terminal endpoint exclusion')


def source_witnesses(data):
    require([(r['J'],r['D']) for r in data['joint_sources']]
            == [(7,5),(15,11),(31,23),(63,47),(127,95),(255,191)],
            'six declared joint sources')
    for row in data['joint_sources']:
        n = row['n']
        require(ar.vp(n+1,2) == row['J'] and ar.vp(n-1,3) == row['D'],
                'same-source joint valuations')
        check_merger(row['new_merger'],n)
    check_certificates(data['base_certificates'],
                       [r['source'] for r in data['base_heads']],1298,6226)
    check_certificates(data['interleaved_certificates'],data['interleaved_heads'],233,1208)
    require(len(data['phase_controls']) == 3, 'three exact phase counterexamples')
    for row in data['phase_controls']:
        n,a = row['n'],row['head']
        require(n % 3 and a % 3 and 4*a == 3*n-1, 'native quarter partner')
        ar.replay(n,row['forward_word'],1)
        ar.replay(a,row['head_word'],1)
        diff = len(row['forward_word'])-len(row['head_word'])
        require(diff == row['sigma_difference'] != 2, 'quarter phase obstruction')
    row = data['phase_controls'][1]
    require((row['n'],row['head'],len(row['forward_word']),len(row['head_word']))
            == (5212499568715,3909374676536,47,115), 'stated phase counterexample')
    for row in data['quarter_phases']:
        wn,wa = ar.trajectory(row['n']),ar.trajectory(row['head'])
        ar.replay(row['n'],wn[:row['n_clock']],row['endpoint'])
        ar.replay(row['head'],wa[:row['head_clock']],row['endpoint'])
        require(len(wn)-len(wa) == 2, 'fixture phase, not universal')
    solutions = []
    for b in range(1,33):
        for d in (range(2,129) if b == 1 else [1]):
            for s in range(129):
                if (9*2**b-2-2**d)*3**s == (4*2**b-2**d)*2**s:
                    solutions.append((b,d,s))
    require(solutions == [(1,5,1)], 'paired shape falsification range')


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    result = {}
    try:
        data = json.loads((HERE/'assets/inputs.json').read_text())
        result['shadow'] = ar.one_extra_checks()
        require(result['shadow']['checked_shadow_pairs'] == 2673, 'declared shadow pairs')
        result['fixed_surplus'] = ar.fixed_excess_limits()
        require([r['D_cap'] for r in result['fixed_surplus']]
                == [3,7,8,14,15,16,53,54,57,59], 'finite seed/loop bounds')
        result['seed_catalogue'] = ar.catalogue_test()
        require(all(r['merger'] is None or r['merger']['small_seed'] == 1
                    for r in result['seed_catalogue']['source_rows']), 'specified seed repair scope')
        checker.check('shadow stripping, fixed-surplus bounds and finite seed repair',True)
        domains(data)
        checker.check('literal whole-height domain tests and native residual controls',True)
        decoders(data)
        checker.check('source-bounded incoming-run completeness tests and endpoint failures',True)
        source_witnesses(data)
        checker.check('exact source mergers, descent certificate induction and phase failure',True)
        result['real_window'] = ar.window_checks()
        result['controls'] = ar.controls()
        require([r['strict_payment_sum'] for r in result['controls']] == [3,11,7,7],
                'signed/quinary control costs')
        rejected = False
        try:
            ar.replay(3,'0')
        except ValueError:
            rejected = True
        require(rejected,'invalid parity is rejected even under optimization')
        checker.check('zero-overlap real construction and literal control cycles',True)
        out = HERE/'output'
        out.mkdir(exist_ok=True)
        (out/'verified.json').write_text(json.dumps(result,indent=2)+'\n')
    except (ValueError,KeyError,IndexError,ArithmeticError,OSError) as error:
        checker.check('all declared evidence obligations',False,str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
