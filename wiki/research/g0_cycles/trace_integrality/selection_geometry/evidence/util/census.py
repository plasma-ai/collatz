"""Exact first tests of the exceptional-set and closing-window proposals.

The entry point runs each declared domain and writes ignored output only.
No random-residue model is treated as a theorem.
"""
import json
import math
import sys
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"
ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
sys.path.insert(0, str(ROOT / 'wiki/research/g0_cycles/trace_integrality/source_arithmetic/evidence'))
from util.controls import controls
from util.windows import bounds, values


from tools import Checker

CHECKER = Checker(quiet=True)

def need(ok, msg):
    if not CHECKER.check(str(msg), bool(ok)):
        raise ArithmeticError(msg)


def words(K, A):
    for c in combinations(range(1, A), K - 1):
        z = (0,) + c + (A,)
        yield tuple(z[i + 1] - z[i] for i in range(K))


def carry(e, m=3):
    s, p = 0, 1
    for a in e:
        s = m*s + p
        p <<= a
    return s


def period(e):
    K = len(e)
    return next(t for t in range(1, K + 1) if K % t == 0 and e == e[:t]*(K//t))


def canon(e):
    return min(e[i:] + e[:i] for i in range(len(e)))


def numerators(e, m=3):
    D = (1 << sum(e)) - m**len(e)
    s = carry(e, m)
    ans = []
    for a in e:
        ans.append(s)
        need((m*s + D) % (1 << a) == 0, 'rotation quotient')
        s = (m*s + D) >> a
    need(s == ans[0], 'closed rotated carries')
    return ans


def height_test(maxK=9):
    result = []
    examples = []
    for K in range(3, maxK + 1):
        for A in range(K, 2*K):
            D = (1 << A) - 3**K
            if D <= 0:
                continue
            row = Counter(K=K, A=A, D=D)
            failures = []
            for original in words(K, A):
                if period(original) != K or canon(original) != original:
                    continue
                ns = numerators(original)
                j = ns.index(max(ns))
                e = original[j:] + original[:j]
                ns = ns[j:] + ns[:j]
                R = [(ns[0]//x).bit_length()-1 for x in ns]
                need(R[0] == 0, 'maximum anchoring')
                E = math.gcd(D, ns[0])
                H = max(R)
                ps = [0]
                for a in e[:-1]:
                    ps.append(ps[-1] + a)
                w = [(1 << s)*3**(K-1-i) for i, s in enumerate(ps)]
                r = [0]*K
                flags = [False, False]
                first = [None, None]
                count = 0

                def visit(i, num, nonzero):
                    nonlocal count
                    if i == K:
                        if not nonzero:
                            return
                        count += 1
                        need(num % (1 << H) == 0, 'positive word has integer carry')
                        target = num >> H
                        checks = [(target - ns[0]) % D == 0, target % E == 0]
                        if any(checks[z] and not flags[z] for z in range(2)):
                            v = tuple(e[z] + r[z] - r[(z+1)%K] for z in range(K))
                            need(min(v) > 0 and sum(v) == A, 'literal exponent decoding')
                            vs = numerators(v)
                            need(vs[0] == target and max(vs) < ns[0], 'strict rational maximum decrease')
                            for z in range(2):
                                if checks[z] and not flags[z]:
                                    flags[z] = True
                                    first[z] = dict(source=e, heights=list(r), target=v,
                                                    source_carry=ns[0], target_carry=target,
                                                    source_den=D//E, E=E, D=D,
                                                    target_den=D//math.gcd(D,target))
                        return
                    top = R[i] if i == 0 else min(R[i], e[i-1]+r[i-1]-1)
                    for h in range(top+1):
                        r[i] = h
                        visit(i+1, num + (w[i] << (H-h)), nonzero or h > 0)

                visit(0, 0, False)
                row['necklaces'] += 1
                row['words'] += K
                row['profiles'] += count
                row['desc_fullD_difference'] += K*flags[0]
                row['desc_actual_source'] += K*flags[1]
                row['nontrivial_E_words'] += K*(E > 1)
                row['nontrivial_E_actual_desc'] += K*(E > 1 and flags[1])
                row['narrow_words'] += K*(H == 0)
                if not flags[1]:
                    failures.append(dict(source=original, E=E, D=D, spread=str(F(max(ns),min(ns)))))
                if flags[1] and not flags[0] and len(examples) < 8:
                    examples.append(first[1])
            row['X_fullD_difference'] = row['words']-row['desc_fullD_difference']
            row['X_actual_source'] = row['words']-row['desc_actual_source']
            out = dict(row, failures_actual_source=failures)
            result.append(out)
            print(json.dumps(dict(row)), flush=True)
    return dict(cells=result, extension_disagreement=examples)


def factor(n):
    out = []
    p = 3
    while p*p <= n:
        if n % p == 0:
            a, q = 0, 1
            while n % p == 0:
                n //= p
                a += 1
                q *= p
            out.append((p,a,q))
        p += 2
    if n > 1:
        out.append((n,1,n))
    return out


def prime_test(maxK=12, minK=3, onlyA=None):
    result = []
    for K in range(minK, maxK+1):
        for A in range(K, 2*K):
            if onlyA is not None and A != onlyA:
                continue
            D = (1 << A)-3**K
            if D <= 0:
                continue
            fs = factor(D)
            counts = [[0,0,0,0] for _ in fs]
            witness = [[None,None] for _ in fs]
            total, prim, whole, wholeprim = 0, 0, 0, 0
            gcds = Counter()
            for e in words(K,A):
                r = carry(e)
                isp = period(e) == K
                total += 1
                prim += isp
                whole += r % D == 0
                wholeprim += isp and r % D == 0
                if isp:
                    gcds[math.gcd(r,D)] += 1
                for z,(p,a,q) in enumerate(fs):
                    hitp, hitq = r % p == 0, r % q == 0
                    counts[z][0] += hitp
                    counts[z][1] += hitq
                    counts[z][2] += isp and hitp
                    counts[z][3] += isp and hitq
                    if isp and hitp and witness[z][0] is None:
                        witness[z][0] = e
                    if isp and hitq and witness[z][1] is None:
                        witness[z][1] = e
            ps = [dict(p=p, exponent=a, power=q, all_prime=c[0], all_power=c[1],
                       primitive_prime=c[2],primitive_power=c[3],
                       uniform_expectation=str(F(prim,p)),
                       prime_witness=w[0], power_witness=w[1])
                  for (p,a,q),c,w in zip(fs,counts,witness)]
            row = dict(K=K,A=A,D=D,words=total,primitive=prim,whole=whole,
                       whole_primitive=wholeprim,primes=ps,primitive_gcd_hist=dict(gcds))
            result.append(row)
            print(json.dumps({k:v for k,v in row.items() if k not in ['primes','primitive_gcd_hist']}
                             | dict(zero_primes=[p['p'] for p in ps if not p['primitive_prime']],
                                    zero_powers=[p['power'] for p in ps if not p['primitive_power']])),flush=True)
    return result


def window_test():
    result = []
    for c in controls():
        m,b,e = c['m'], c['b'], tuple(c['source'])
        if not ((m==3 and b in [-1,191,277,233,499]) or m==5):
            continue
        xs = c['source_values']
        K = len(e)
        records = []
        totals = Counter()
        precision = 1 << 80
        expected, expected_primitive, raw_expected = 0,0,0
        for j in range(K):
            rot, X = e[j:]+e[:j], xs[j:]+xs[:j]
            for t in range(2,K):
                P = rot[:t-1]
                S = sum(P)
                r = carry(P+(1,),m)
                lo,hi = bounds(P+(1,),m,b)
                for k in range(lo,hi+1):
                    v = P+(k,)
                    delta = (1 << (S+k))-m**t
                    mod = abs(delta)//math.gcd(abs(delta),abs(b))
                    raw, reduced = r % abs(delta), r % mod
                    ys = values(P,k,m,b)
                    need((reduced==0)==(ys[0].denominator==1), 'full target modulus, including forcing')
                    prim = period(v)
                    totals['candidates'] += 1
                    totals['raw_zeros'] += raw==0
                    totals['closing'] += reduced==0
                    totals['nonfixed_candidates'] += prim>1
                    totals['nonfixed_closing'] += (prim>1 and reduced==0)
                    expected += precision//mod
                    raw_expected += precision//abs(delta)
                    expected_primitive += (precision//mod)*(prim>1)
                    if reduced==0:
                        for a,y,z in zip(v,ys,ys[1:]+ys[:1]):
                            need(y.denominator==1 and y>0 and int(y)%2 and
                                 m*y+b==(1<<a)*z,'literal positive odd return')
                        q=(F(X[0])-ys[0])/(1 << (S+1))
                        need(q.denominator==1 and q!=0,'one actual source residue')
                        need(prim<t+1 and prim<K,'original period decrease')
                    rec=dict(phase=j,t=t,k=k,delta=delta,modulus=mod,
                             raw_residue=raw,reduced_residue=reduced,primitive_period=prim)
                    if reduced==0:
                        rec['target']=[int(y) for y in ys]
                    records.append(rec)
        row = dict(m=m,b=b,K=K,A=sum(e),source=e,source_values=xs,**totals,
                   uniform_null_interval=[str(F(expected,precision)),str(F(expected+totals['candidates'],precision))],
                   uniform_null_sum_float=expected/precision,
                   uniform_nonfixed_null_interval=[str(F(expected_primitive,precision)),
                       str(F(expected_primitive+totals['nonfixed_candidates'],precision))],
                   uniform_nonfixed_null_float=expected_primitive/precision,
                   raw_uniform_null_interval=[str(F(raw_expected,precision)),
                       str(F(raw_expected+totals['candidates'],precision))],records=records)
        result.append(row)
        print(json.dumps({k:v for k,v in row.items() if k not in ['records','uniform_null_interval',
             'uniform_nonfixed_null_interval','raw_uniform_null_interval','source','source_values']}),flush=True)
    return result


if __name__ == '__main__':
    which = sys.argv[1]
    if which == 'heights':
        result = height_test()
    elif which == 'primes':
        result = prime_test()
    elif which == 'windows':
        result = window_test()
    elif which == 'near_primes':
        result = prime_test(17,17,27)
    else:
        raise ValueError(which)
    (HERE / (which+'.json')).write_text(json.dumps(result,indent=2)+'\n')
