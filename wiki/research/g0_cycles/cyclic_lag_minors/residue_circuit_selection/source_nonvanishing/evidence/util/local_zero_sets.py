"""Exact first tests of precision-collapse quantifiers and zero-set repair.

Run under the declared memory wrapper. Does not import or run a census.
"""
from nonvanishing_paths import OUTPUT, ROOT, SUPPORT
from checks import require
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, factorial, gcd
from pathlib import Path
import json

OUT = OUTPUT/'local_zero_sets.json'


def source(word, mu=3, c=1):
    a = sum(word)
    s = b = 0
    for e in word:
        s = mu * s + c * 2**b
        b += e
    d = 2**a - mu**len(word)
    root = F(s, d)
    xs = [root]
    for e in word:
        xs.append((mu * xs[-1] + c) / 2**e)
    require((xs[-1] == root), 'local_zero_sets: xs[-1] == root')
    return d, s, xs


def mass_interval(word):
    a, k = sum(word), len(word)
    d = 2**a - 3**k
    require((d > 0), 'local_zero_sets: d > 0')
    mass = F(0)
    b = 0
    for j, e in enumerate(word):
        depth = a*j//k - b
        mass += F(2)**(-depth)
        b += e
    return F(3**k, 6*d)*mass, F(2**a, 3*d)*mass


def local_class(bits, left, right, mu=3, c=1):
    p, s = 1, 0
    for j in range(right):
        if bits[j % len(bits)]:
            p, s = mu*p, mu*s+c*2**j
    u = 2**right
    r2 = -s*pow(p, -1, u) % u if u > 1 else 0
    s = t = 0
    for j in range(-left):
        if bits[(left+j) % len(bits)]:
            s, t = mu*s+c*2**j, t+1
    v = mu**t
    r3 = s*pow(2**(-left), -1, v) % v if v > 1 else 0
    r = r2 + u*((r3-r2)*pow(u, -1, v) % v) if v > 1 else r2
    return r, u*v


def class_nodes(r, q, lo, hi):
    start, stop = ceil((lo-r)/q), floor((hi-r)/q)
    return [r+q*j for j in range(start, stop+1)]


def norm(x, mu=3):
    x = F(x)
    a, b = abs(x.numerator), x.denominator
    if not a:
        return F(0)
    for p in (2, mu):
        while a % p == 0:
            a //= p
        while b % p == 0:
            b //= p
    return F(a, b)


def binomial_filter(x, first, q, degree):
    value = F(1)
    for j in range(degree):
        value *= (x-first-q*j)/q
    return value/factorial(degree)


out = {}
# A minimum-rooted source, with no use of a numerical approximation.
w = (1, 1, 3)
d, s, xs = source(w)
lo, hi = mass_interval(w)
bits = [b for e in w for b in [1]+[0]*(e-1)]
r, q = local_class(bits, 0, 2)
nodes = class_nodes(r, q, lo, hi)
require(((d, s, xs[0], lo, hi, r, q, nodes) == (
    5, 19, F(19,5), F(9,4), F(16,3), 3, 4, [3])), 'local_zero_sets: (d, s, xs[0], lo, hi, r, q, nodes) == (\n    5, 19, F(19,5), F(9,4), F(16,3), 3, 4, [3])')
require((xs[0] == min(xs)), 'local_zero_sets: xs[0] == min(xs)')
bound = max(abs(lo-3), abs(hi-3))/q
require((bound == F(7,12) and 0 < abs(xs[0]-3)/q < 1), 'local_zero_sets: bound == F(7,12) and 0 < abs(xs[0]-3)/q < 1')
require(((s-d*3) == 4), 'local_zero_sets: (s-d*3) == 4')  # Nonvanishing from closure; no integral-root avoidance.
for k in range(-5, 6):
    require(((r+q*k-3) % q == 0), 'local_zero_sets: (r+q*k-3) % q == 0')
out['pc_ii_counterexample'] = dict(word=w, D=d, S=s, root=str(xs[0]),
    interval=list(map(str,(lo,hi))), Q=q, residue=r, nodes=nodes,
    P='X-3', M=q, bound=str(bound), value=str(xs[0]-3),
    closure_at_only_node=s-d*3, cleared_value=str(5*(xs[0]-3)),
    cleared_norm=str(norm(5*(xs[0]-3))))

# A literal two-row, degree-one evaluation minor at a shifted source phase.
# Its compatible lift repeats the trivial cycle, while its full word is primitive.
w = (2,1,2,2,2,2)
d, s, xs = source(w)
lo, hi = mass_interval(w)
bits = [b for e in w for b in [1]+[0]*(e-1)]
r, q = local_class(bits,0,3)
nodes = class_nodes(r,q,lo,hi)
bound = max(abs(1-lo),abs(1-hi))/8
require((r == 1 and q == 8 and nodes == [1] and bound < 1), 'local_zero_sets: r == 1 and q == 8 and nodes == [1] and bound < 1')
require((xs[0] != xs[1] and (xs[1]-xs[0]) == (1-xs[0])/4), 'local_zero_sets: xs[0] != xs[1] and (xs[1]-xs[0]) == (1-xs[0])/4')
for k in range(-4,5):
    x = r+q*k
    y = (3*x+1)//4
    require(((3*x+1) % 4 == 0 and x % 2 == y % 2 == 1), 'local_zero_sets: (3*x+1) % 4 == 0 and x % 2 == y % 2 == 1')
    require(((y-x) % 2 == 0), 'local_zero_sets: (y-x) % 2 == 0')
require((len(set(xs[:-1])) == len(w)), 'local_zero_sets: len(set(xs[:-1])) == len(w)')
out['literal_pair_counterexample'] = dict(word=w,D=d,S=s,
    root=str(xs[0]), minimum=str(min(xs)), interval=list(map(str,(lo,hi))),
    Q=q,residue=r,nodes=nodes,P='(1-X)/4',M=2,
    bound=str(bound),value=str(xs[1]-xs[0]),
    root_is_minimum=False, all_odd_labels=list(map(str,xs[:-1])))

# The same primitive source rooted at its actual minimum. The divisor window
# crosses the closing seam. Nonvanishing uses the full primitive closed word;
# its scope is explicitly larger than this three-row congruence window.
w=(1,2,2,2,2,2)
d,s,xs=source(w)
lo,hi=mass_interval(w)
bits=[b for e in w for b in [1]+[0]*(e-1)]
r,q=local_class(bits,-2,1)
nodes=class_nodes(r,q,lo,hi)
bound=max(abs(1-lo),abs(1-hi))/6
require((xs[0]==min(xs) and xs[0]==F(1805,1319)), 'local_zero_sets: xs[0]==min(xs) and xs[0]==F(1805,1319)')
require(((lo,hi,r,q,nodes)==(F(729,1319),F(4096,1319),1,6,[1])), 'local_zero_sets: (lo,hi,r,q,nodes)==(F(729,1319),F(4096,1319),1,6,[1])')
require((bound==F(2777,7914)<1), 'local_zero_sets: bound==F(2777,7914)<1')
require((xs[0]-xs[-2]==(1-xs[0])/3==F(-162,1319)), 'local_zero_sets: xs[0]-xs[-2]==(1-xs[0])/3==F(-162,1319)')
for k in range(-4,5):
    x=1+6*k
    previous=(4*x-1)//3
    require(((4*x-1)%3==0 and previous%2==x%2==1), 'local_zero_sets: (4*x-1)%3==0 and previous%2==x%2==1')
    require(((x-previous)%2==0), 'local_zero_sets: (x-previous)%2==0')
out['minimum_rooted_seam_pair'] = dict(word=w,D=d,S=s,root=str(xs[0]),
    interval=list(map(str,(lo,hi))),Q=q,residue=r,nodes=nodes,
    divisor_window=[-2,1],P='(1-X)/3',M=2,bound=str(bound),
    value=str(xs[0]-xs[-2]),nonvanishing_scope='full primitive closed word, A=11, K=6',
    literal_cleared_value=-162,cleared_norm=str(norm(-162)))

# A naked semantic closure implication does not imply an ideal identity over Z[X].
# 5m=19 has no integer solution, so it implies 2|1; nevertheless
# 1 is not in (2,19-5X), by evaluating modulo 2 at X=1.
require(((19-5*1) % 2 == 0 and 1 % 2 != 0), 'local_zero_sets: (19-5*1) % 2 == 0 and 1 % 2 != 0')
out['semantic_ideal_distinction'] = {'D':5,'S':19,'M':2,'P':'1',
    'local_modular_solution':1,'P_mod_M':1}

# First tests of the root polynomial, all denominators displayed.
tests=[]
for degree in range(1,9):
    q, first = 12, 7
    lo, hi = F(first)-F(q*3,4), F(first+q*(degree-1))+F(q*2,3)
    nodes = class_nodes(first,q,lo,hi)
    require((nodes == [first+q*j for j in range(degree)]), 'local_zero_sets: nodes == [first+q*j for j in range(degree)]')
    for k in range(-10,degree+11):
        require((binomial_filter(F(first+q*k),first,q,degree).denominator == 1), 'local_zero_sets: binomial_filter(F(first+q*k),first,q,degree).denominator == 1')
    # Exact finite values test the formula; the written inequality is the proof.
    vals=[binomial_filter(lo+(hi-lo)*F(j,128),first,q,degree) for j in range(129)]
    require((max(map(abs,vals)) < 1), 'local_zero_sets: max(map(abs,vals)) < 1')
    a=F(first)+F(q,7)
    if a in nodes:
        raise AssertionError('test requires a noninteger source')
    val=binomial_filter(a,first,q,degree)
    require((val != 0 and abs(val) < 1), 'local_zero_sets: val != 0 and abs(val) < 1')
    tests.append(dict(degree=degree, denominator=q**degree*factorial(degree),
        nodes=nodes,sample_max=str(max(map(abs,vals))),rational_value=str(val)))
out['zero_set_filter_first_tests']=tests

# Correct native maps and literal clearings. Every ordinary value stays integral.
control_specs=[('unit 19/5',(1,1,3),3,1),('unit 5/7',(1,3),3,1),
    ('3x-1 at 5',(1,2),3,-1),('3x-1 at 17',(1,1,1,2,1,1,4),3,-1),
    ('5x+1 at 13',(1,1,5),5,1),('5x+1 at 17',(1,3,3),5,1),
    ('negative -1',(1,),3,1),('negative -5',(1,2),3,1),
    ('negative -17',(1,1,1,2,1,1,4),3,1)]
controls=[]
for name,w,mu,c in control_specs:
    d,s,xs=source(w,mu,c)
    q=xs[0].denominator
    require((gcd(q,2*mu)==1), 'local_zero_sets: gcd(q,2*mu)==1')
    ys=[q*x for x in xs]
    require((all(y.denominator==1 for y in ys)), 'local_zero_sets: all(y.denominator==1 for y in ys)')
    require((all((mu*ys[j]+q*c)/2**w[j]==ys[j+1] for j in range(len(w)))), 'local_zero_sets: all((mu*ys[j]+q*c)/2**w[j]==ys[j+1] for j in range(len(w)))')
    for i,j in product(range(len(w)), repeat=2):
        if ys[i] != ys[j]:
            require((norm(ys[i]-ys[j],mu) >= 1), 'local_zero_sets: norm(ys[i]-ys[j],mu) >= 1')
    controls.append(dict(name=name,mu=mu,c=c,word=w,root=str(xs[0]),
        clearing=q,cleared_forcing=q*c))
out['native_controls']=controls
OUT.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({key:value for key,value in out.items()
    if key not in ['zero_set_filter_first_tests','native_controls']},indent=2))
print('PASS exact quantifier witnesses, 8 root-filter degrees, 9 native sources and clearings.')
