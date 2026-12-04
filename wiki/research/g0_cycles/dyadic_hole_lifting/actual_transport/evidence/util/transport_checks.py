"""Bounded countertests of KR, cluster extensions, and full-alphabet repair.

All inputs are retained literal sources; no asymptotic inference is sampled.
Run through the owning evidence entry point.
"""
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
from fractions import Fraction
from math import gcd
import json
import sys

UTIL = Path(__file__).resolve().parent
HERE = UTIL.parent / 'output'
ASSETS = UTIL.parent / 'assets'
HERE.mkdir(exist_ok=True)
from affine_responses import Source, Q, Z, PERMS, need, log2
from wrapped_responses import form, height, gamma_pair
from local_ratio import triangle as _triangle


def triangle(src, labels):
    f = _triangle(src, labels)
    if f and f['coeff'][labels[-1]] < 0:
        f['coeff'] = {i: -v for i, v in f['coeff'].items()}
    if f:
        need(src.value({i:f['u']*v for i,v in f['coeff'].items()}) == f['value'], 'consistent positive-top orientation')
    return f


def literals():
    d = json.loads((ASSETS/'literal_inputs.json').read_text())['long_source']
    w = []
    for t, p in zip(d['types'], d['permutations']):
        w += [1]*4 if t else list(PERMS[p])
    w += [1, d['closing']]
    large = json.loads((ASSETS/'residual_inputs.json').read_text())['low'][1]['word']
    return [('K306', Source(w), (range(4, 10), range(150, 156), range(278, 284))),
            ('K15601', Source(large), (range(6), range(7784, 7790), range(15560, 15566)))]


def intercept(src, i):
    return Q(src.nums[i], src.D) - src.mu(0, i)*Q(src.nums[0], src.D)


def tail(src, i):
    # The full inverse constant includes the closing edge's additive term.
    return src.mu(0, i)*src.F0/3 - intercept(src, i)


def gi(src, f, g, initial):
    gam = gamma_pair(f, g)
    initial = set(initial)
    lam = sum((c*src.mu(0, i) for i, c in gam.items()), Q(0))
    upper = sum((c*src.mu(0, i) for i, c in gam.items() if i not in initial), Q(0))
    w0 = src.P*lam + upper/3
    rhs = sum((c*intercept(src, i) if i in initial else -c*tail(src, i)
               for i, c in gam.items()), Q(0))
    need(f['value']-g['value']-src.F0*w0 == rhs, 'independent GI on actual vectors')
    return gam, w0


def match_check(src, f, g):
    if f['labels'][1] > g['labels'][1]:
        f, g = g, f
    a, b, c = f['labels']; ap, bp, cp = g['labels']
    pw = src.mu(b, bp); r = bp-b; F = src.S[bp]-src.S[b]
    delta = g['m']-f['m']; m, d = f['m'], f['d']
    need(d == g['d'] and cp-c == r and src.S[cp]-src.S[c] == F, 'EL implications')
    need(g['U'] == f['U']/pw/Q(2)**delta, 'actual AMP')
    x = lambda i: Q(src.nums[i], src.D)
    cb = x(bp)/pw-x(b); cc = x(cp)/pw-x(c)
    kappa = intercept(src, a)-intercept(src, ap)/pw+cb
    v = 1-Q(2)**(-delta)
    gam, w0 = gi(src, f, g, (a, ap))
    gap = f['value']-g['value']
    eta = tail(src, b)+intercept(src, ap)/pw-cb
    rhs = f['U']*((Q(2)**m-1)*kappa-v*eta+Q(2)**m*(Q(2)**d-1)*(cb-cc))
    need(gap-src.F0*w0 == rhs, 'KR exact identity')
    need((cb-cc)*Z(3)**r == int((cb-cc)*Z(3)**r), 'upper inverse-constant denominator')
    need(kappa*Z(3)**r*Q(2)**(src.S[a]+src.S[ap]) == int(kappa*Z(3)**r*Q(2)**(src.S[a]+src.S[ap])), 'kappa denominator')
    shift = (ap == a+r and src.w[a:ap] == src.w[b:bp])
    need((kappa == 0) == shift, 'shared-prefix BU implication')
    need((cb == cc) == (src.w[b:bp] == src.w[c:cp]), 'equal-upper-map implication')
    if not kappa and cb == cc:
        need(gap == f['U']*v*(x(b)-x(a)), 'post-BU gap')
    return dict(labels=[list(f['labels']), list(g['labels'])], delta=delta,
                m=m, d=d, kappa=str(kappa), upper_equal=cb==cc,
                response_log2=log2(w0), gap_log2=log2(gap),
                shift=shift, U=str(f['U']))


def leading_fixtures(src, windows):
    groups = defaultdict(list)
    for labs in product(*windows):
        f = triangle(src, labs)
        if f:
            groups[f['key']].append(f)
    count = nz = z = different = 0
    examples = []
    for grp in groups.values():
        for f, g in combinations(grp, 2):
            row = match_check(src, f, g)
            count += 1; nz += bool(row['delta']); z += row['shift']; different += not row['upper_equal']
            if len(examples) < 4:
                examples.append(row)
    return dict(matches=count, nonzero_carry=nz, kappa_zero=z, different_upper_words=different, examples=examples)


def pattern_fixtures(src, windows):
    lo, mid, hi = [list(w) for w in windows]
    result = dict(pattern_210_111=0, mixed_straddling_pair=0, gi=0, singleton_lower_bound=0)
    # Declared bounded grid, including actual primitive divisors and contents.
    for a, b, c, aa, bb, cc in zip(lo, lo[1:]+lo[:1], mid, reversed(lo), reversed(mid), hi):
        if a == b:
            continue
        f, g = form(src, sorted((a,b,c))), form(src, (aa,bb,cc))
        if not f or not g or len(f['coeff']) != 3 or len(g['coeff']) != 3:
            continue
        gam, w0 = gi(src, f, g, lo)
        got = gam[cc]
        need(got == -g['u']*g['coeff'][cc], 'isolated top exact local slope')
        W = height(src, cc)-height(src, aa)
        # Canonical top magnitude >= 2^(W/2-1); use its squared integer version.
        need(abs(g['coeff'][cc])**2*4 >= Z(1)<<W, 'all-divisor singleton magnitude')
        result['singleton_lower_bound'] += 1
        result['pattern_210_111'] += 1; result['gi'] += 1
    for labs in ((lo[0],mid[0],hi[0]),(lo[0],lo[1],hi[0]),(lo[0],hi[0],hi[1])):
        f = form(src, labs)
        if not f or len(f['coeff']) != 3:
            continue
        for p in ((lo[2],hi[2]), (hi[2],hi[3]), (lo[2],lo[3])):
            g = form(src, p)
            if not g:
                continue
            gi(src, f, g, lo)
            result['mixed_straddling_pair'] += 1; result['gi'] += 1
    # The harder case: triangle wholly in a high local cluster, crossing pair.
    tf = []
    for labs in combinations(hi,3):
        f = form(src,labs)
        if f:
            tf.append(f)
    pairs = [form(src,(a,c)) for a,c in product(lo,hi)]
    pg = defaultdict(list)
    for g in pairs:
        if g:
            c = g['labels'][1]
            pg[g['u']*g['coeff'][c]*src.mu(0,c)].append(g)
    matches=[]
    for f in tf:
        slope=sum((f['u']*v*src.mu(0,i) for i,v in f['coeff'].items()),Q(0))
        for g in pg.get(slope,[]):
            gam,w0=gi(src,f,g,lo)
            a,c=g['labels']
            need(sum((v*src.mu(0,i) for i,v in gam.items() if i in hi),Q(0))==0,'local high cancellation')
            const=sum((f['u']*v*intercept(src,i) for i,v in f['coeff'].items()),Q(0))-g['u']*g['coeff'][c]*intercept(src,c)
            root=-const/gam[a]
            need(f['value']-g['value']==gam[a]*(Q(src.nums[a],src.D)-root),'retained affine root')
            matches.append(dict(triangle=list(f['labels']),pair=list(g['labels']),
                                reduced=len(f['coeff'])==2,root=str(root),close=0<abs(f['value']-g['value'])<2))
    result['local_high_matches']=len(matches)
    result['local_high_examples']=matches[:12]
    result['local_high_roots']=sorted(set(r['root'] for r in matches))
    return result


def word_image(word,start=Fraction(0)):
    for e in word:
        start=(3*start+1)/2**e
    return start


def prefix_collision():
    words=((1,2,3,1,3),(1,8,1))
    need(word_image(words[0])==word_image(words[1])==Fraction(527,1024),
         'fixed full-alphabet shared-prefix collision')
    return dict(words=words,value='527/1024',total_exponent=10)


def check_bod(src):
    need(src.D>0 and src.K==306 and src.E==485, 'positive retained convergent source')
    for i in range(0,304,4):
        w=src.w[i:i+4]
        need(w==(1,1,1,1) or w in PERMS, 'literal BOD block')
    need(src.w[304]==1 and src.w[305]>=1, 'literal suffix and closing edge')



def main():
    out={}
    for name,src,windows in literals():
        print('checking',name,flush=True)
        out[name]=dict(leading=leading_fixtures(src,windows),patterns=pattern_fixtures(src,windows))
        print(name,{k:v for k,v in out[name]['patterns'].items() if not isinstance(v,list)},flush=True)
    # The retained positive-target witness and its complete three-comparison chain.
    d=json.loads((ASSETS/'actual_sign_input.json').read_text())
    src=Source(d['word']); check_bod(src); fs=[triangle(src,tuple(l)) for l in d['labels']+[d['chain_third']]]
    rows=[match_check(src,fs[i],fs[j]) for i,j in ((0,1),(1,2),(0,2))]
    need(fs[0]['key']==fs[1]['key'], 'all actual leading amplitudes agree')
    need([str(f['U']) for f in fs[:2]]==['1/216','1/162'], 'actual primitive amplitudes')
    need([(f['s'],f['t'],int(f['g'])) for f in fs[:2]]==[(3,3,1),(1,3,3)], 'actual prime contents and primitive divisors')
    beta=src.mu(0,5)-src.mu(0,2)/src.mu(145,146)
    v=1-Q(2)**(-rows[0]['delta'])
    need(-beta/v==Q(51,128), 'actual positive sign target')
    need(abs(fs[0]['value']-fs[1]['value'])>2, 'counterexample is not close')
    out['actual_sign']={'R':str(-beta/v),'units':[str(f['u']) for f in fs[:2]]}

    # Row 0 is oriented 145->146, row 1 146->147, row 2 145->147.
    p12=src.mu(fs[0]['labels'][1],fs[1]['labels'][1])
    need(Q(rows[2]['kappa'])==Q(rows[0]['kappa'])+Q(rows[1]['kappa'])/p12,'chain kappa cocycle')
    out['chain']=rows
    out['full_alphabet_prefix_collision']=prefix_collision()
    print('prefix collision',out['full_alphabet_prefix_collision'],flush=True)
    (HERE/'transport_checks_results.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    main()
