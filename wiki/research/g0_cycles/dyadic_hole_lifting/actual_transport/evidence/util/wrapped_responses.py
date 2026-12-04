"""First tests of strict, long-terminal and closing-coordinate mechanisms."""
from itertools import combinations
from functools import reduce
from math import gcd
import json
from affine_responses import Source, Q, Z, PERMS, ASSETS, HERE, need, log2, decomposition, permutation_tests, c_backward

def height(src, i):
    n, d = src.nums[i], src.D
    h = n.bit_length()-d.bit_length()
    return h if (n >= d << h if h >= 0 else n << -h >= d) else h-1

def form(src, labels):
    if len(labels) == 2:
        coeff = dict(zip(labels, (1, -1)))
        div = 1
    else:
        hs = {i:height(src, i) for i in labels}
        H = max(hs.values())
        ws = {i: Z(1) << (H-hs[i]) for i in labels}
        ii = sorted(labels, key=lambda i:(ws[i]*src.nums[i],i))
        cc = [ws[ii[1]]-ws[ii[2]], ws[ii[2]]-ws[ii[0]], ws[ii[0]]-ws[ii[1]]]
        if not any(cc):
            cc = [1,-2,1]
        div = abs(reduce(gcd, cc))
        coeff = {i:c//div for i,c in zip(ii,cc) if c}
    n = sum(c*src.nums[i] for i,c in coeff.items())
    if not n:
        return None
    s = int(abs(n).bit_scan1())
    rem = abs(n) >> s
    t = 0
    while rem % 3 == 0:
        rem //= 3
        t += 1
    u = Q(1 if n>0 else -1,(Z(1)<<s)*Z(3)**t)
    return dict(labels=labels, coeff=coeff, div=div, u=u, s=s, t=t,
                value=Q(rem,src.D))

def gamma_pair(f1, f2):
    gamma = {}
    for f, sign in ((f1, 1),(f2,-1)):
        for i,c in f['coeff'].items():
            gamma[i] = gamma.get(i,Q(0)) + sign*f['u']*c
    return {i:v for i,v in gamma.items() if v}

def compact_form(f):
    return dict(labels=f['labels'],coeff={str(i):str(c) for i,c in f['coeff'].items()},
                divisor=str(f['div']), unit=str(f['u']), contents=[f['s'],f['t']],
                log2_norm=log2(f['value']))

def wrapped(src, gamma, split):
    """Independently build backward terminal slopes and constants from closing."""
    initial = {i:v for i,v in gamma.items() if i<=split}
    terminal = {i:v for i,v in gamma.items() if i>split}
    mu = {0:Q(1)}
    off = {0:Q(0)}
    for i in range(max(initial,default=0)):
        mu[i+1] = 3*mu[i]/(Z(1)<<src.w[i])
        off[i+1] = (3*off[i]+1)/(Z(1)<<src.w[i])
    qclose = Z(1)<<src.w[-1]
    vt = {src.K-1:Q(1,3)}
    at = {src.K-1:Q(-1,3)}
    for i in range(src.K-2,min(terminal,default=src.K-1)-1,-1):
        vt[i] = Q(Z(1)<<src.w[i],3)*vt[i+1]
        at[i] = ((Z(1)<<src.w[i])*at[i+1]-1)/3
    A = sum((v*mu[i] for i,v in initial.items()),Q(0))
    B = sum((v*off[i] for i,v in initial.items()),Q(0))
    T = sum((v*vt[i] for i,v in terminal.items()),Q(0))
    C = sum((v*at[i] for i,v in terminal.items()),Q(0))
    U = A+qclose*T
    need(src.value(gamma) == U*Q(src.nums[0],src.D)+B+C,'full backward wrapped identity')
    lam = sum((v*src.mu(0,i) for i,v in gamma.items()),Q(0))
    upper = sum((v*src.mu(0,i) for i,v in terminal.items()),Q(0))
    w = src.P*lam+upper/3
    need(w == src.P*U,'middle response is P times complete wrapped slope')
    return dict(slope=U, constant=B+C, response=w, A=A, terminal=qclose*T)

def main():
    data = json.loads((ASSETS/'residual_inputs.json').read_text())
    report = dict(strict=[],long=[],closing_zero_test={})
    for source in data['low']:
        src = Source(source['word'])
        # Fixed first test, stopping at the first pair and first genuine triangle.
        picked = []
        for size in (2,3):
            for inds in combinations(range(28),size):
                f = form(src,inds)
                if f and 0 < f['value'] < 1 and len(f['coeff']) == size:
                    picked.append(f)
                    break
        rows = []
        for f in picked:
            gam = {i:f['u']*c for i,c in f['coeff'].items()}
            dec = decomposition(src,gam)
            counts = permutation_tests(src,dec,{})
            rows.append(dict(form=compact_form(f), responses=dec['responses'],
                             log2_slopeP=log2(src.P*dec['lam']), permutations=counts))
        report['strict'].append(dict(K=src.K,h=src.h,rows=rows))
        print('strict first test',src.K,'examples',len(rows),flush=True)
    literal = json.loads((ASSETS/'literal_inputs.json').read_text())
    d = literal['long_source']
    w = []
    for t,p in zip(d['types'],d['permutations']):
        w += [1]*4 if t else list(PERMS[p])
    w += [1,d['closing']]
    src = Source(w)
    f1,f2 = [form(src,labs) for labs in ((9,153,283),(5,154,284))]
    gam = gamma_pair(f1,f2)
    dec = decomposition(src,gam)
    tests = permutation_tests(src,dec,{})
    wraps = []
    for left,right in zip(dec['labs'],dec['labs'][1:]):
        if right-left >= 16:
            wr = wrapped(src,gam,left)
            wraps.append(dict(cut=left,next=right,log2_wrapped_slope=log2(wr['slope']),
                              log2_middle_response=log2(wr['response']),zero=not wr['slope']))
    report['long'].append(dict(K=src.K, forms=[compact_form(f1),compact_form(f2)],
                              responses=dec['responses'], permutations=tests, wraps=wraps,
                              log2_gap=log2(dec['value'])))
    # An exact closing relation is a necessary negative control for PSB:
    # all interior blocks have zero response but its constant is not discarded.
    gam = {src.K-1:Q(3),0:Q(-(Z(1)<<src.w[-1]))}
    wr = wrapped(src,gam,0)
    need(wr['slope'] == 0 and wr['constant'] == -1 and src.value(gam) == -1,
         'exact closing relation has zero response and retained constant')
    report['closing_zero_test'] = dict(value=-1,slope_zero=True,
        scope='unnormalized relation, not an actual gap of original normalized forms')
    # A complete literal counterexample to omitting 1/rho before the support.
    before = Source([3,1,1,1]*4+[3])
    after = Source([1,3,1,1]+[3,1,1,1]*3+[3])
    fa,fb = form(before,[4,5]),form(before,[5,6])
    need(fa['u']==Q(1,6) and fb['u']==Q(-1,24),'actual K17 pair normalizers')
    gamma = gamma_pair(fa,fb)
    bd = decomposition(before,gamma)
    delta = after.value(gamma)-before.value(gamma)
    omitted = bd['lam']*before.P*before.mu(4,bd['a'])*(c_backward(after.w[:4])-c_backward(before.w[:4]))
    need(delta != omitted and delta == omitted/before.rho,'essential before-support rho factor')
    need(delta == Q(-10911744,5077565) and omitted == Q(-43003674279,20797706240),
         'exact retained before-support counterexample')
    report['before_support_counterexample'] = dict(K=17,E=27,units=[str(fa['u']),str(fb['u'])],
        actual_change=str(delta),omitted_factor_prediction=str(omitted),rho=str(before.rho))
    (HERE/'wrapped_responses.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report['long'],indent=2),flush=True)

if __name__ == '__main__':
    main()
