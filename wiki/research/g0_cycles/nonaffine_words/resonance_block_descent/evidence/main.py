"""Replay resonance obstructions, full-conductor block descents and repairs.

Run from the repository root with uv run --no-sync python -O and this path.
Full and --quick perform identical exact checks. Standard library and
tools.Checker only. Inputs resolve relative to this file. Outputs are freshly
regenerated in output/ and are not premises. The large native example is
reconstructed from complete exponent-position inputs, not from a search log.
This is author evidence; native examples do not establish ordinary coverage.
"""
import contextlib
import gc
import io
import json
from math import gcd
from pathlib import Path
import runpy
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
OUT = HERE / 'output'
sys.path.insert(0, str(HERE / 'util'))
sys.set_int_max_str_digits(50000)
from block_redistribution import carry, compositions, need, orbit


def assemble(blocks, offsets):
    return tuple(e for u, s in zip(blocks, offsets)
                 for e in tuple(u[:-1]) + (u[-1] + s,))


def native83():
    data = json.loads((HERE/'assets/native83.json').read_text())
    h, B, p = data['h'], data['B'], data['p']
    need((h, B, p) == (5906, 9360, 83), 'exact native parameters')
    def decode(positions):
        need(len(positions) == B-h and len(set(positions)) == B-h,
             'complete distinct two positions')
        need(all(0 <= i < h-1 for i in positions), 'fixed final exponent')
        u = [1]*h
        for i in positions:
            u[i] = 2
        return tuple(u)
    blocks = tuple(decode(v) for v in data['source_block_twos'])
    need(len(blocks) == 5, 'five actual source blocks')
    sw = assemble(blocks, data['source_offsets'])
    K, A = len(sw), sum(sw)
    D = (1 << A)-3**K
    G = gcd(D, carry(sw))
    need((K,A,G) == (29530,46804,83) and D % (83*83), 'full conductor powers')
    d = D//G
    X = orbit(sw, d)
    need(X is not None and len(set(X)) == K, 'literal primitive source')
    need(min(X) > 218*d and 3**K-(1 << K) > 24*D, 'exact source height guards')
    need([carry(u) % p for u in blocks] == [2,0,44,40,13], 'actual block carries')
    admitted = []
    for offsets in compositions(4,5):
        tw = assemble(blocks, offsets)
        C = carry(tw)
        denominator = G//gcd(G,C)
        if denominator == 1:
            admitted.append(offsets)
        else:
            need(denominator == 83, 'full target denominator')
    need(admitted == [(0,0,0,0,4)], 'all 70 offset layouts classified')
    rebuilt = list(blocks)
    rebuilt[data['replaced_block']] = decode(data['replacement_twos'])
    need(data['replaced_block'] == 0 and carry(rebuilt[0]) % p == 6,
         'source-coupled replacement carry')
    tw = assemble(rebuilt, data['target_offsets'])
    need(data['target_offsets'] == [0,1,0,1,2], 'retained nonlocal repair')
    need(gcd(D,carry(tw)) == G, 'same full native conductor both ways')
    Y = orbit(tw,d)
    need(Y is not None and len(set(Y)) == K, 'literal primitive repair')
    need(min(Y) > 218*d and max(Y) < max(X), 'nontrivial original-rank descent')
    changed = [i for i,(e,f) in enumerate(zip(sw,tw)) if e != f]
    gaps = [(changed[(i+1) % len(changed)]-j) % K for i,j in enumerate(changed)]
    span = K-max(gaps)+1
    need((len(changed),span) == (2863,17719) and span > K//2, 'nonlocal edit support')
    S = [0]
    for e in sw+sw:
        S.append(S[-1]+e)
    anchor = next(i for i in range(K) if S[i+K//2]-S[i] == A//2)
    need(anchor == 1862 and gcd(K,A) == 2, 'actual equal half')
    Dh,E = (1 << (A//2))-3**(K//2), (1 << (A//2))+3**(K//2)
    need(Dh % p == 0 and E % p != 0, 'cancelled prime belongs to minus factor')
    need(E//gcd(E,carry(sw)) > 1, 'upper factor remains uncancelled')
    (OUT/'native83.json').write_text(json.dumps(dict(K=K,A=A,G=G,
        source_floor=min(X)//d,target_floor=min(Y)//d,
        admitted_offsets=admitted,changed_exponents=len(changed),edit_span=span),indent=2)+'\n')


def pair_witnesses():
    from block_redistribution import source
    for item in json.loads((HERE/'assets/pair_returns.json').read_text()):
        w,d,X,_ = source(item['h'],item['B'])
        certificate = item['witness']
        i,j,r,sign = certificate['labels']
        z = abs((X[i] << r)+sign*X[j])
        z //= z & -z
        need(z == int(certificate['seed']) and d == int(certificate['forcing']),
             'literal pair seed')
        tw = tuple(certificate['target_word'])
        Y = orbit(tw,d)
        need(Y is not None and len(set(Y)) == len(tw) > 1, 'actual target period')
        need(Y[0] == min(Y) and (len(Y),max(Y)) < (len(X),max(X)), 'original rank')
        x = z
        for _ in range(certificate['transient_length']):
            n = 3*x+d
            x = n//(n & -n)
        need(x == Y[0], 'complete declared transient')


def local_algebra():
    from first_tests import necklaces, lag_rows
    from corank import factor, matrix_mod, rank_mod_p, local_smith_vals
    from itertools import product
    image_checks = 0
    for K in range(2,10):
        for A in range((3**K).bit_length(),2*K):
            D = (1 << A)-3**K
            for w in necklaces(K,A):
                C = carry(w)
                for p,s in factor(D).items():
                    if C % (p**s):
                        continue
                    M = matrix_mod(w,p**s)
                    v = [pow(3,K-1-j,p**s) for j in range(K)]
                    need(all(sum(v[j]*M[j][t] for j in range(K)) % (p**s) == 0
                             for t in range(K)), 'source admission hyperplane')
                    if rank_mod_p(M,p) == K-1:
                        vals = local_smith_vals(M,p,s)
                        need(vals == [0]*(K-1)+[s], 'full prime-power corank-one image')
                        image_checks += 1
    lag_checks = 0
    for K in range(2,9):
        for high in (5,7,9):
            for w in product((1,high),repeat=K):
                if w != min(w[j:]+w[:j] for j in range(K)):
                    continue
                if any(w == w[:q]*(K//q) for q in range(1,K) if K % q == 0):
                    continue
                D = (1 << sum(w))-3**K
                if D <= 0:
                    continue
                d = D//gcd(D,carry(w))
                X = orbit(w,d)
                S = [0]
                for e in w:
                    S.append(S[-1]+e)
                def prefix(j):
                    return S[j % K]+(j//K)*S[-1]
                for row in lag_rows(w):
                    t,b,N = row['t'],row['lo'],row['N']
                    for p,k in factor(N).items():
                        q = p**k
                        admitted = all((X[j]-X[(j-t) % K]) % q == 0 for j in range(K))
                        if D % p:
                            need(admitted, 'unramified lag admission')
                        else:
                            rho = pow(2,b,q)*pow(3,-t,q) % q
                            phi = [pow(3,-j,q)*pow(2,prefix(j),q)*
                                   (X[j % K]-X[(j-t) % K]) % q for j in range(K)]
                            need(len(set(phi)) == 1 and admitted == (phi[0] == 0),
                                 'constant obstruction at full prime power')
                            delta = sum(pow(3,-j-1,q)*pow(2,prefix(j),q)
                                        for j in range(-t,0)) % q
                            need(phi[0] == ((1-rho)*X[0]+rho*d*delta) % q,
                                 'exact anchor residue equation')
                            if rho == 1 and D % q == 0 and (K//gcd(K,t)) % p:
                                need(admitted, 'period-guarded resonant admission')
                        lag_checks += 1
    need(image_checks > 0 and lag_checks > 0, 'nonempty local algebra domains')
    (OUT/'local_algebra.json').write_text(json.dumps(dict(image_checks=image_checks,
        lag_prime_power_checks=lag_checks),indent=2)+'\n')


def tables():
    def read(name):
        return json.loads((OUT/(name+'.json')).read_text())
    need(read('template_checks')['counts']['source_words'] == 2623, 'complete base-word cell')
    need(read('template_checks')['counts']['primitive_sources'] == 2623, 'original source periods')
    need(read('template_checks')['counts']['strict_extra_target_cancellation'] == 206,
         'stronger-target inverse failures')
    spectral = read('first_tests')['spectral']['stats']
    need((spectral['words'],spectral['incidences'],spectral['high_corank'],
          spectral['p_gt_k'],spectral['no_period_divisibility']) ==
         (151814,11312,2546,449,402), 'declared complete spectral cell')
    need(read('repairs')['half_channel']['stats'] ==
         dict(equal_half=303110,full_E_cancel=14,with_lag=0), 'complete equal-half cell')
    need(all(not r['admitted'] for r in read('repairs')['spectral'][1]['targets']),
         'all 35 shorter positive words reject')
    need(len(read('repairs')['spectral'][1]['targets']) == 35, 'shorter word domain')
    need(all(r['count'] == 15 and r['useful'] == 10 for r in read('block_redistribution')),
         'all 70 layouts on six explicit resonant sources')
    need(all(r['direct']['labels'] is None and r['one_edge_entry']['labels'] is None
             for r in read('pair_entry')), 'exact direct-entry and bounded one-edge failures')
    need(all(not r['cycles'] for r in read('reset_tests')['reset_graphs']),
         'complete interior reset graph controls')
    reset = read('reset_tests')
    need([r['patterns'] for r in reset['patterns']] == [7,28,158,82,1235],
         'declared prefix-pattern counts')
    need([r['small_pair_relations'] for r in reset['numerical']] == [44,50,50]
         and all(r['small_pair_relations'] == r['edge_pairs']
                 and r['affine_three_label_resets'] == 0 for r in reset['numerical'])
         and [r['equal_edge_four_label_resets'] for r in reset['numerical']] == [315,342,339],
         'complete bounded numerical-reset domain')
    need([(r['vertices'],r['edges']) for r in reset['reset_graphs']] ==
         [(32,18),(1146,419),(0,0),(12,2)], 'complete interior graph sizes')
    pair = read('pair_family')
    need(all(r['seeds'] == 810 and r['limit'] == 12000 for r in pair), 'bounded pair domain')
    need([(r['stats'].get('closed',0),r['stats'].get('nonconstant_rank_drop',0),
           r['stats'].get('unclosed_at_cap',0)) for r in pair] ==
         [(810,124,0),(436,277,374),(0,0,810)], 'bounded pair classifications')


def main():
    evidence_parser(__doc__).parse_args()
    OUT.mkdir(exist_ok=True)
    checker = Checker()
    jobs = [('local prime powers',local_algebra), ('native83 witness and repair',native83),
            ('literal pair witnesses',pair_witnesses)]
    for name in ('first_tests','repairs','local_half','resonant_family',
                 'block_resultants','template_checks','scope_checks','block_redistribution',
                 'unequal_blocks','adaptive_offsets','reset_tests','pair_family','pair_entry'):
        jobs.append((name,lambda name=name: runpy.run_path(str(HERE/'util'/(name+'.py')),
                                                         run_name='__main__')))
    jobs.append(('fresh finite coverage',tables))
    for name,run in jobs:
        start = time.monotonic()
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                run()
        except Exception as error:
            checker.check(name,False,str(error))
            return checker.finish()
        checker.check(name,True)
        print(f'{name}: {time.monotonic()-start:.1f}s',flush=True)
        gc.collect()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
