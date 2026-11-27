"""Exact portable replay for the source plateau, complete graph and clearance controls.

Required words and full coefficient witnesses are owner-relative assets.
Every theorem check uses common.need and remains enabled under python -O.
All arithmetic is integer or rational; logarithms are display only.
Finite tests do not prove any cofinal selected-price estimate.
"""
import json
import math
import random
import sys
from fractions import Fraction as Q
from flint import fmpz_mat, fmpq_mat, fmpz_poly, nmod_mat, ctx
from .common import ASSETS, need
from .lattice import Source, normal_basis, integer_kernel, integer_source, conv, I_value, v2, flat, unflat, wnorm, lg
from .literal_words import literal
from .fiber_families import point
from .fiber_retention import form_check
from .pd_density import depth

RHO=Q(2,3)
sys.set_int_max_str_digits(0)

def read(name):
    return json.loads((ASSETS/('clearance_'+name)).read_text())

def check(A,c,m):
    form_check(A,c,m)
    need(min(point(A))>=0 and any(point(A)),'nonzero full positive point image')

def pd_info(word):
    a = depth(word)
    score = [3 * r - 2 * t for t, r in enumerate(a)]
    pd = []
    top = -10 ** 100
    for t in range(len(word) - 1, -1, -1):
        if score[t] >= top:
            pd.append(t)
            top = score[t]
    return (sorted(pd), a)

def orbit(x0, nodd):
    """Odd iterates x_j, evens E_j before them, literal c_j."""
    x, E, xs, Es, c = (x0, 0, [], [], [0] * nodd)
    while len(xs) < nodd:
        if x % 2:
            xs.append(x)
            Es.append(E)
            x = (3 * x + 1) // 2
        else:
            c[len(xs)] += 2 ** E
            E += 1
            x //= 2
    return (xs, Es, c)

def source_identities(x0, ms):
    C = x0 + 1
    stop = 8 * max(ms) + 8
    xs, Es, c = orbit(x0, stop)
    s = conv(c, c, stop)
    G = []
    for j, cj in enumerate(c):
        a = cj + (C if j == 0 else 3 * G[-1])
        need(a % 2 == 0, 'a % 2 == 0')
        G.append(a // 2)
        need(G[j] == 2 ** Es[j] * (xs[j] + 1) // 2, 'G[j] == 2 ** Es[j] * (xs[j] + 1) // 2')
        need(v2(G[j]) == Es[j] + v2(xs[j] + 1) - 1, 'v2(G[j]) == Es[j] + v2(xs[j] + 1) - 1')
        need(2 ** v2(xs[j] + 1) <= xs[j] + 1, '2 ** v2(xs[j] + 1) <= xs[j] + 1')
    out = []
    for m in ms:
        N = 2 * m - 2
        eps = min([v2(c[j]) for j in range(m, stop) if c[j]] + [v2(s[j]) for j in range(m, stop) if s[j]])
        need(Es[(stop + 1) // 2 - 1] >= eps >= Es[(m + 1) // 2 - 1], 'Es[(stop + 1) // 2 - 1] >= eps >= Es[(m + 1) // 2 - 1]')
        GG = conv(G, G, N)
        T = [2 * GG[j] - (3 * GG[j - 1] if j else 0) for j in range(N)]
        B = normal_basis(Source(c, C), m)
        gcdI = 0
        for A in B:
            P0, P1, P2 = A
            Q1 = [P1[a] - 2 * C * P2[a] for a in range(m)]
            R = [P0[a] - C * P1[a] + C * C * P2[a] for a in range(m)]
            h = [a + b for a, b in zip(conv(G, Q1, N), conv(T, P2, N))]
            need(all((2 * h[k] == 3 * h[k - 1] for k in range(m, N))), 'all((2 * h[k] == 3 * h[k - 1] for k in range(m, N)))')
            need(h[m - 1] % 2 ** (m - 2) == 0, 'h[m - 1] % 2 ** (m - 2) == 0')
            t = h[m - 1] // 2 ** (m - 2)
            I = I_value(A, C, m)
            need(I == -2 ** N * t and I % 2 ** (N + eps) == 0, 'I == -2 ** N * t and I % 2 ** (N + eps) == 0')
            need(R == [-2 * h[k] + (3 * h[k - 1] if k else 0) for k in range(m)], 'R == [-2 * h[k] + (3 * h[k - 1] if k else 0) for k in range(m)]')
            need(sum((abs(R[k]) * Q(2, 3) ** k for k in range(m))) == sum((2 * abs(h[k] * Q(2, 3) ** k - (h[k - 1] * Q(2, 3) ** (k - 1) if k else 0)) for k in range(m))), 'sum((abs(R[k]) * Q(2, 3) ** k for k in range(m))) == sum((2 * abs(h[k] * Q(2, 3) ** k - (h[k - 1] * Q(2, 3) ** (k - 1) if k else 0)) for k in range(m)))')
            gcdI = math.gcd(gcdI, I)
        rec = dict(x0=x0, C=C, m=m, rank=len(B), eps2_exact=eps, Ehalf=Es[(m + 1) // 2 - 1], v2_gcd_minus_N=v2(gcdI) - N, tail_cut=stop, tail_safe=True)
        print(json.dumps(rec), flush=True)
        out.append(rec)
    return out

def clock_build(stages, tight=False):
    initial = 256 if tight else 64
    w = [1] * initial
    starts = [0]
    ends = [initial]
    us = [initial]
    data = []
    E = 0
    for i in range(1, stages + 1):
        U = us[-1]
        b = U // 8
        slack = 2 * (i + 1).bit_length()
        if tight:

            def ok(bb):
                return 2 ** (E + U + 35 * bb + 2 * i + 25 + slack) <= 3 ** (U + 20 * bb)
            lo = 0
            hi = U
            need(ok(lo) and (not ok(hi)), 'ok(lo) and (not ok(hi))')
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if ok(mid):
                    lo = mid
                else:
                    hi = mid
            b = lo
            need(b >= U // 8 and ok(b) and (not ok(b + 1)), 'b >= U // 8 and ok(b) and (not ok(b + 1))')
        r = 14 * b + 2 * i + 24
        data.append(dict(i=i, U=U, b=b, r=r, E=E, slack=slack, tight=tight))
        w += ([0] + [1] * 20) * b + [0]
        starts.append(len(w))
        w += [1] * r
        ends.append(len(w))
        us.append(U + 20 * b + r)
        E += b + 1
    return (w + [0], starts, ends, us, data)

def clock_windows(tight=False):
    w, starts, ends, us, data = clock_build(2 if tight else 3, tight)
    c = literal(w)
    pd, depths = pd_info(w)
    E = 0
    j = 0
    pow3 = 1
    maxkap = -math.inf
    for t, v in enumerate(w):
        if not v:
            E += 1
            continue
        ex = depths[t] + E + j - (256 if tight else 64)
        need(ex < 0 or 2 ** ex <= pow3, 'ex < 0 or 2 ** ex <= pow3')
        maxkap = max(maxkap, depths[t] + E - (math.log2(3) - 1) * j)
        pow3 *= 3
        j += 1
    q = [1] + [0] * 19 + [-2]
    output = []
    for record in data:
        i, U, b, r, E = (record[k] for k in ('i', 'U', 'b', 'r', 'E'))
        newU = us[i]
        m = U // 2 + 1
        newm = newU // 2 + 1
        delta = newm - m
        T = U + delta
        J = U + 20 * (b + 1)
        deg_bound = max(m - 1 + 40, m - 2 + U + 20, m - 2 + 2 * U)
        need(min(T, J) > deg_bound, 'min(T, J) > deg_bound')
        need(newU >= 5 * U and E * 32 <= U, 'newU >= 5 * U and E * 32 <= U')
        p = conv(q, c[:U], U + 1)
        p[U] += 2 ** E
        need(p[-1] == 2 ** E, 'p[-1] == 2 ** E')
        A = [conv(p, p, newm), [-2 * x for x in conv(p, q, newm)], conv(q, q, newm)]
        check(A, c, newm)
        need(all((x > 0 for x in point(A))), 'all((x > 0 for x in point(A)))')
        linear = [[-x for x in p], q, [0]]
        contact = next((k for k, x in enumerate(Source(c, None).series(linear, J + 1)) if x))
        need(contact == J and 2 * J >= newU, 'contact == J and 2 * J >= newU')
        minpd = min((depths[t] for t in pd if starts[i - 1] <= t < ends[i - 1]))
        need(minpd == (6 * i + 70 + 4) // 5, 'minpd == (6 * i + 70 + 4) // 5')
        rank = None
        if i <= (1 if tight else 2):
            s = conv(c, c, T)
            rows = [[(c if a == 1 else s)[ell - k] % 65537 for a in (1, 2) for k in range(m - 1)] for ell in range(m, T)]
            rank = int(nmod_mat(rows, 65537).rank())
            need(rank == 2 * (m - 1), 'rank == 2 * (m - 1)')
        record.update(newU=newU, m=m, newm=newm, delta=delta, required_contact=T, rational_contact=J, numerator_degree_bound=deg_bound, modular_high_rank=rank, transfer_rank=0, clearance=6 * i + 70, minimum_pd_depth=minpd, clock_at_next_start=r + E + b + 1 - (math.log2(3) - 1) * (U + 20 * b), square_price=str(wnorm(A)), square_logprice=lg(wnorm(A)))
        if i == 1:
            record['form'] = A
        output.append(record)
        print(json.dumps({k: v for k, v in record.items() if k not in ('form', 'square_price')}), flush=True)

def thin_build(stages=24, seed=19):
    rng = random.Random(seed)
    w = [1, 0, 1, 1, 0, 0, 1, 0]
    starts = []
    rows = []
    d = 12
    j = sum(w)
    E = len(w) - j
    grows = [[1, 1, 0], [1, 1, 1, 0], [1, 1, 1, 1, 0]]
    while 2 ** (d + E + j) * 9 > 3 ** j:
        w += rng.choice(grows)
        j = sum(w)
        E = len(w) - j
    starts.append(len(w))
    w += [1] * d
    for i in range(1, stages):
        U = sum(w)
        E = len(w) - U
        d = 12 + i
        q = 6 + i.bit_length()
        G = (3 * d - q) // 2
        rhs = 2 ** (d + E + G + U) * (i + 3) ** 2
        A = 0
        while 3 ** (U + A) < rhs:
            A += 1
        B = G - A
        need(A >= 1 and A + 1 <= B <= 2 * A + 1, 'A >= 1 and A + 1 <= B <= 2 * A + 1')
        evens = [2] * (B - 1 - A) + [1] * (2 * A + 1 - B)
        rng.shuffle(evens)
        need(len(evens) == A and sum(evens) + 1 == B, 'len(evens) == A and sum(evens) + 1 == B')
        w += [0]
        for e in evens:
            w += [1] + [0] * e
        need(len(w) - U - E == G, 'len(w) - U - E == G')
        j = sum(w)
        newE = len(w) - j
        need(2 ** (d + newE + j) * (i + 3) ** 2 <= 3 ** j, '2 ** (d + newE + j) * (i + 3) ** 2 <= 3 ** j')
        need(A == 0 or 2 ** (d + E + G + U) * (i + 3) ** 2 > 3 ** (U + A - 1), 'A == 0 or 2 ** (d + E + G + U) * (i + 3) ** 2 > 3 ** (U + A - 1)')
        starts.append(len(w))
        w += [1] * d
        rows.append(dict(i=i, U=U, G=G, A=A, B=B, d=d, Q=3 * d - 2 * G, newU=sum(w), m=sum(w) // 2 + 1))
    w.append(0)
    pd, depth = pd_info(w)
    pdset = set(pd)
    for s in starts[:-1]:
        need(s in pdset, 's in pdset')
    for (s, t), row in zip(zip(starts, starts[1:]), rows):
        need(not [a for a in pd if s + depth[s] <= a < t], 'not [a for a in pd if s + depth[s] <= a < t]')
        need(min((depth[a] for a in pd if s <= a < s + depth[s])) == (row['Q'] + 4) // 5, "min((depth[a] for a in pd if s <= a < s + depth[s])) == (row['Q'] + 4) // 5")
    return (w, starts, rows)

def ceilroot(q):
    r = math.isqrt(q.numerator // q.denominator)
    return r + (r * r * q.denominator < q.numerator)

def graph_replay(path):
    row = json.loads(path.read_text())
    m = row['m']
    N = 2 * m - 2
    d = m - row['oldm']
    C = row['C']
    c = row['coefficients']
    scale = 3 ** (m - 1)
    A = row['form']
    cert = row['certificate']
    L = cert['lift']
    Z = cert['kernel']
    s = len(Z)
    D = int(cert['denominator'])
    nums = [int(x) for x in cert['numerators']]
    b = cert['rounded']
    for V in [A, L] + Z:
        need(len(V) == 3 and all((len(p) == m for p in V)), 'three full coefficient arrays')
        need(V[1][-1] == V[2][-1] == 0, 'native caps')
        need(not any(Source(c, C).series(V, N)), 'complete native contact')
    image = (lambda V: [I_value(V, C, m)]) if C is not None else lambda V: [int(v * scale) for v in point(V)]
    need(image(A) == image(L), 'same original point/source image')
    need(all((x >= 0 for x in image(A))) and any(image(A)), 'nonzero selected image')
    need(A[1][:d] + A[2][:d] == L[1][:d] + L[2][:d], 'same full head')
    need(all((not any(image(V)) and (not any(V[1][:d] + V[2][:d])) for V in Z)), 'joint image/head kernel')
    if Z:
        K = fmpz_mat([[x for p in V for x in p] for V in Z])
        SNF = K.snf()
        need(all((SNF[i, i] == 1 for i in range(s))), 'ambient saturation')
    cols = [(j, a) for j in range(3) for a in range(m if j == 0 else m - 1)]
    square = conv(c, c, N)
    rows = [[int(k == a) if j == 0 else (c if j == 1 else square)[k - a] if k >= a else 0 for j, a in cols] for k in range(N)]
    if C is None:
        rows += [[(-1 if z == 1 else 1) * 2 ** a * 3 ** (m - 1 - a) if j == z else 0 for j, a in cols] for z in range(3)]
    else:
        rows += [[(-C) ** j * 2 ** a * 3 ** (m - 1 - a) for j, a in cols]]
    rows += [[int(j == z and a == k) for j, a in cols] for z in (1, 2) for k in range(d)]
    need(all((65537 % p for p in range(2, 257))), 'rank modulus prime')
    modular_rank = int(nmod_mat([[x % 65537 for x in rr] for rr in rows], 65537).rank())
    need(modular_rank == len(cols) - s, 'complete kernel dimension, by exact rank sandwich')
    zi = [flat(V, m) for V in Z]
    li = flat(L, m)
    ai = flat(A, m)
    need(ai == [li[j] + sum((b[i] * zi[i][j] for i in range(s))) for j in range(3 * m)], 'original integer reconstruction')
    means = [D * li[j] + sum((nums[i] * zi[i][j] for i in range(s))) for j in range(3 * m)]
    need(all((sum((x * y for x, y in zip(means, z))) == 0 for z in zi)), 'exact orthogonal projection')
    w = [sum((abs(x) for x in z)) for z in zi]
    bound = Q(sum((abs(x) for x in means)) + sum((abs(D * b[i] - nums[i]) * w[i] for i in range(s))), D * scale)
    expected = Q(row.get('correction_bound', row.get('near_bound')))
    need(bound == expected and wnorm(A) == Q(row['price']) <= bound, 'full correction price')
    residues = [x % D for x in nums]
    squares = [means[j] ** 2 + sum((residues[i] * (D - residues[i]) * zi[i][j] ** 2 for i in range(s))) for j in range(3 * m)]
    variance = Q(sum((math.isqrt(x) + (math.isqrt(x) ** 2 != x) for x in squares)), D * scale)
    need(variance == Q(row['variance_bound']), 'exact old second-moment comparison')
    theta2 = Q(math.prod(w) ** 2, int((fmpz_mat(zi) * fmpz_mat(zi).transpose()).det())) if s else Q(1)
    if 'theta_squared' in row:
        need(theta2 == Q(row['theta_squared']), 'exact orthogonality defect')
    orig = fmpz_mat([li] + zi)
    origdet = int((orig * orig.transpose()).det())
    graph = fmpz_mat([means + [-nums[i] * w[i] for i in range(s)]] + [[0] * (3 * m) + [D * w[j] if j == i else 0 for j in range(s)] for i in range(s)])
    graphdet = int((graph * graph.transpose()).det())
    need(Q(graphdet, D ** (2 * (s + 1)) * origdet) == theta2, 'exact graph/native volume ratio')
    factor = math.isqrt(3 * m) + (math.isqrt(3 * m) ** 2 != 3 * m) + s * ceilroot(theta2)
    rng = random.Random(26)
    for _ in range(20):
        u = rng.randrange(-2, 3)
        bb = [rng.randrange(-2, 3) for i in range(s)]
        v = [u * li[j] + sum((bb[i] * zi[i][j] for i in range(s))) for j in range(3 * m)]
        cost = Q(sum((abs(u * x) for x in means)) + sum((abs(D * bb[i] - u * nums[i]) * w[i] for i in range(s))), D * scale)
        norm = Q(sum((abs(x) for x in v)), scale)
        need(norm <= cost <= factor * norm, 'graph norm comparison')
    if C is not None:
        need(I_value(A, C, m) == int(row['source_value']) and I_value(A, C, m) % 2 ** N == 0, 'original unchanged-source integer')
        need(I_value(A, C, m) == -2 ** N * int(row['plateau']), 'root-centred plateau')
    print(path.name, 'complete kernel, full price, volume and norm comparison passed', flush=True)
    return dict(file=path.name, tail_rank=s, theta_squared=str(theta2), modular_rank=modular_rank, correction_bound=str(bound), checks='passed')

def square_class(c, m, shift):
    a = (m - 1 - shift) // 2
    b = (m - 2 - shift) // 2
    n = m - 1 - shift // 2
    if min(a, b) < 0:
        return dict(shift=shift, rank=0)
    rows = [[c[k - j] if k >= j else 0 for j in range(b + 1)] for k in range(a + 1, n)]
    K = integer_kernel(rows, b + 1)
    rec = dict(shift=shift, rank=len(K))
    if not K:
        return rec
    cand = []
    for q in K:
        p = conv(q, c, a + 1)
        A = [[0] * shift + v for v in (conv(p, p, m - shift), [-2 * x for x in conv(p, q, m - shift)], conv(q, q, m - shift))]
        need(not any(Source(c, None).series(A, 2 * m - 2)), 'not any(Source(c, None).series(A, 2 * m - 2))')
        need(A[1][-1] == A[2][-1] == 0, 'A[1][-1] == A[2][-1] == 0')
        cand.append((wnorm(A), A))
    price, A = min(cand, key=lambda t: t[0])
    rec.update(price=str(price), logprice=lg(price), form=A, cone=bool(all((x >= 0 for x in point(A))) and any(point(A))))
    return rec

WORDS = None
BASIS = {}


def source_word(kind):
    global WORDS
    if WORDS is None:
        WORDS=read('words.json')
        need(set(WORDS)=={'dense','sparse','seed2','thin'},'exact finite word domains')
        for row in WORDS.values():
            need(all(type(x) is int and x in (0,1) for x in row['word']),'literal binary input array')
    row=WORDS[kind]
    return row['word'],row['starts']


def basis_data(c,m,extra=0):
    key=(tuple(c[:2*m-2+extra]),m,extra)
    if key not in BASIS:
        B=normal_basis(Source(list(key[0]),None),m,extra)
        if not B:
            BASIS[key]=(B,None)
        else:
            raw=fmpz_mat([flat(V,m) for V in B])
            red,transform=raw.lll(transform=True)
            need(transform*raw==red and abs(int(transform.det()))==1,'complete unimodular native reduction')
            B=[unflat([int(red[i,j]) for j in range(red.ncols())],m) for i in range(red.nrows())]
            gram=red*red.transpose()
            perm,left,diagonal,upper=gram.fflu()
            r=len(B)
            need(perm==fmpz_mat([[int(i==j) for j in range(r)] for i in range(r)]),'positive Gram minors require no pivoting')
            prev=1;pivots=[]
            for i in range(r):
                minor=int(upper[i,i]);need(minor>0,'positive exact Gram minor')
                pivots.append(Q(minor,prev));prev=minor
            BASIS[key]=(B,min(pivots)/3**(2*(m-1)))
    return BASIS[key]


def even_counts(w):
    es=[];e=0
    for b in w:
        if b:es.append(e)
        else:e+=1
    return es


def graph_certificates():
    expected={('dense',37,65),('seed2',23,37),('seed2',33,57),('x27',31,56),
              ('x4098',2,4),('thin',27,45),('thin',32,55),('thin',37,65)}
    paths=sorted(ASSETS.glob('clearance_head_*_graph.json'))
    need(len(paths)==len(expected),'all eight graph witnesses are retained')
    seen=set()
    paths.append(ASSETS/'clearance_head_seed2_23_37_projection.json')
    for path in paths:
        row=json.loads(path.read_text());m=row['m'];N=2*m-2
        case=(row['kind'],row['oldm'],m)
        if row.get('graph'):seen.add(case)
        if row['C'] is None:
            w,_=source_word(row['kind']);c=literal(w)
        else:
            need(row['kind']=='x'+str(row['C']-1),'declared ordinary source is unchanged')
            _,_,c=orbit(row['C']-1,N)
        need(row['coefficients']==c[:N],'full witness uses exactly its declared literal source')
        graph_replay(path)
        Z=row['certificate']['kernel'];s=len(Z);zi=[flat(V,m) for V in Z]
        if s:
            mat=fmpz_mat(zi);gram=fmpq_mat(mat*mat.transpose());pivots=[]
            for i in range(s):
                pivot=gram[i,i];need(pivot>0,'kernel Gram pivot positive')
                pivots.append(Q(int(pivot.numerator),int(pivot.denominator)))
                for j in range(i+1,s):
                    mu=gram[j,i]/pivot
                    need(2*mu*mu<=1,'exact weak LLL size reduction')
                for j in range(i+1,s):
                    for k in range(j,s):
                        val=gram[j,k]-gram[j,i]*gram[i,k]/pivot
                        gram[j,k]=gram[k,j]=val
            need(all(2*b>=a for a,b in zip(pivots,pivots[1:])),'exact weak LLL adjacent length ratio')
            theta2=Q(math.prod(sum(abs(x) for x in z) for z in zi)**2,int((mat*mat.transpose()).det()))
            need(theta2<=(3*m)**s * 2**(s*(s-1)//2),'polynomial fixed-rank orthogonality defect')
        if row['C'] is not None:
            full=normal_basis(Source(c,row['C']),m)
            g=math.gcd(*(I_value(V,row['C'],m) for V in full))
            need(g==int(row['primitive_source']) and I_value(row['form'],row['C'],m)==g*row['source_multiple'],
                 'complete original source ideal and unrestricted multiplier')
        if row['kind']=='thin':
            _,lo=basis_data(c,m)
            need(lo>=Q(row['native_lower2']),'saved old native lower bound is certified by complete Gram data')
    need(seen==expected,'exact graph witness coverage')
    c,C,_=integer_source(2,24)
    native=normal_basis(Source(c,C),12)
    need(native and all(I_value(V,C,12)==0 for V in native),'captured C3 entire source image zero: selected infinity')
    for H in (2,3,10,10**6):
        need(Q(1)+H*abs(Q(1,H))==2,'rank-one second-moment overpayment has exact graph price two')


def full_windows_and_gains():
    for kind in ('dense','sparse','seed2'):
        w,starts=source_word(kind);c=literal(w);es=even_counts(w);pd,d=pd_info(w)
        anchors=[t for t in pd if w[t] and (t==0 or not w[t-1])]
        endpoints={sum(w[:s+d[s]])//2+1:(s,s+d[s]) for s in starts}
        data=read('windows_'+kind+'.json');gains=read('gains_'+kind+'.json')
        expected={'dense':[29,37,45,54,65],'sparse':[27,31,36,43,50,58],'seed2':[10,23,37,57]}[kind]
        need([r['m'] for r in data]==expected,'exact ordered native window domain')
        need(len(data)==len(gains),'every retained endpoint has its gain row')
        previous=None;sumq=0;first=data[0]
        for row,gainrow in zip(data,gains):
            m=row['m'];check(row['form'],c,m)
            need(wnorm(row['form'])==Q(row['price']),'full original endpoint witness price')
            B,lo=basis_data(c,m)
            need(len(B)==row['rank'] and lo>=Q(row['lower2']),'complete native rank and certified all-nonzero lower bound')
            need(row['Ehalf']==es[(m+1)//2-1] and gainrow['m']==m,'unchanged safe half-prefix valuation and endpoint')
            if previous:
                oldm=previous['m'];delta=m-oldm
                K,klow=basis_data(c,oldm,delta)
                need(len(K)==row['transfer_rank'],'complete old-cap transfer rank')
                if K:
                    need(klow>=Q(row['transfer_lower2']),'all-nonzero transfer lower certificate')
                    if 'transfer_form' in row:
                        form_check(row['transfer_form'],c,oldm,delta)
                        need(wnorm(row['transfer_form'])==Q(row['transfer_price']),'entire transfer upper price')
                else:need(row['transfer_lower2']=='None','zero transfer class retains infinity')
                pst,pen=endpoints[oldm];st,_=endpoints[m]
                between=[t for t in anchors if pst<=t<=st]
                need(between[0]==pst and between[-1]==st,'same actual finite pd anchors')
                qsum=sum(3*d[y]-2*(y-x-d[x]) for x,y in zip(between,between[1:]))
                direct=3*d[st]-2*(st-pen)
                need(qsum==direct+5*sum(d[t] for t in between[1:-1]),'all intermediate pd anchors are charged')
                sumq+=qsum
                de=row['Ehalf']-previous['Ehalf']
                ratio=Q(4,3)**(2*delta)*2**(2*de)*Q(previous['lower2'])/Q(row['price'])**2
                total=Q(4,3)**(2*(m-first['m']))*2**(2*(row['Ehalf']-first['Ehalf']))*Q(first['lower2'])/Q(row['price'])**2
                need(qsum==gainrow['block_Q'] and sumq==gainrow['sumQ'],'exact accumulated clearance')
                need(ratio==Q(gainrow['gain_ratio2']) and total==Q(gainrow['total_ratio2']),'exact local and cumulative native saving ratios')
                if kind=='seed2' and oldm in (23,37):
                    need(Q(row['transfer_lower2'])*Q(2,3)**(2*delta)>2**28*Q(row['price'])**2,
                         'full new head is more than fourteen bits cheaper than every old zero-head form')
            previous=row
        print(kind,'complete native windows and clearance gains passed',flush=True)


def shifted_squares():
    for kind in ('dense','seed2'):
        w,_=source_word(kind);c=literal(w)
        windows={r['m']:r for r in read('windows_'+kind+'.json')}
        cases=read('shifted_squares_'+kind+'.json')
        need(list(windows)==[r['m'] for r in cases],'all declared square comparison orders retained exactly once')
        for row in cases:
            m=row['m'];prices=[]
            for saved in row['rows']:
                current=square_class(c,m,saved['shift'])
                need(current['rank']==saved['rank']<=1,'every complete shifted linear system is absent or a ray')
                if current['rank']:
                    need(current['form']==saved['form'] and current['price']==saved['price'],'exact primitive shifted-square class price')
                    prices.append(Q(current['price']))
                    # Primitive q and p make the multivariate square primitive.
                    a=(m-1-saved['shift'])//2;b=(m-2-saved['shift'])//2;n=m-1-saved['shift']//2
                    rr=[[c[k-j] if k>=j else 0 for j in range(b+1)] for k in range(a+1,n)]
                    q=integer_kernel(rr,b+1)[0];p=conv(q,c,a+1)
                    need(math.gcd(*(p+q))==1,'primitive rational linear ray has no hidden denominator discount')
            need(len(row['rows'])==m-1 and prices,'all monomial shifts are covered')
            old=windows[m];allow=Q(4,3)**(m-1)*2**old['Ehalf']
            need((min(prices)>allow)==row['all_shifted_squares_exceed_safe_R2'],'exact scope of finite square allowance failure')
            if row['all_shifted_squares_exceed_safe_R2']:
                need(Q(old['price'])<min(prices),'full positive quadratic has strictly lower price')
            witness=row['discriminant_nonsquare']
            if witness:
                A=old['form'];disc=fmpz_poly(A[1])**2-4*fmpz_poly(A[0])*fmpz_poly(A[2])
                value=int(disc(witness['z']))
                need(value==int(witness['value']) and (value<0 or math.isqrt(value)**2!=value),'exact nonsquare evaluation excludes rational factorization')
        print(kind,'all shifted square classes and irreducible witnesses passed',flush=True)


def balance_lower():
    w=[]
    for i in range(1,150):w += [1]*(i+3)+[0]
    c=literal(w);es=even_counts(w)
    for m in (50,65,80,100):
        B=normal_basis(Source(c[:2*m-2],None),m);r=len(B)
        T=fmpz_mat([flat(V,m) for V in B]);det=int((T*T.transpose()).det())
        H=fmpz_mat([[V[1][0],V[2][0]] for V in B]).hnf()
        hrows=[[int(H[i,j]) for j in range(2)] for i in range(H.nrows()) if any(H[i,j] for j in range(2))]
        need(len(hrows)==2 and abs(int(fmpz_mat(hrows).det()))==1,'complete constant-head covolume one')
        left=3**(2*r*(m-1))*27**(m*r);right=32**(m*r)*det
        eh=es[(m+1)//2-1]
        need(left>right and left<=right*2**(2*eh*r),'bare finite balance fails, sharpened allowance is not refuted')
    print('four exact head/volume comparisons passed',flush=True)


def thin_tests():
    w,starts,transitions=thin_build()
    retained=read('words.json')['thin']
    need(''.join(map(str,w[:starts[0]]))=='10110010111101101111011011110110111011101111011101111011011110111011011101110111011101101110111011011110','displayed infinite-rule initial word')
    need(w==retained['word'] and starts==retained['starts'] and transitions==retained['transitions'],
         'exact thin-clearance generator and all finite transitions')
    need(3**125>2**198 and 3**200<2**317,'exact rational bounds on beta')
    need([(r['A'],r['B']) for r in transitions[:6]]==[(7,9),(6,11),(8,10),(7,12),(8,13),(9,13)],
         'six initial integer feasibility cases')
    es=even_counts(w)
    rows=[read(f'head_thin_{old}_{m}_graph.json') for old,m in ((27,45),(32,55),(37,65))]
    gains=read('gains_thin_graph.json');sumq=0;first=rows[0]
    for old,new,t,saved in zip(rows,rows[1:],transitions,gains):
        a,b=old['m'],new['m'];de=es[(b+1)//2-1]-es[(a+1)//2-1]
        ratio=Q(4,3)**(2*(b-a))*2**(2*de)*Q(old['native_lower2'])/Q(new['correction_bound'])**2
        sumq+=t['Q']
        total=Q(4,3)**(2*(b-first['m']))*2**(2*(es[(b+1)//2-1]-es[(first['m']+1)//2-1]))
        total*=Q(first['native_lower2'])/Q(new['correction_bound'])**2
        need(ratio==Q(saved['gain_ratio2']) and total==Q(saved['cumulative_ratio2']),'full graph correction gain ratios')
        need(b==t['m']==saved['m'] and sumq==saved['sumQ'],'same paid endpoint and complete clearance')
        need(ratio**25>=2**t['Q'] and total**25>=2**sumq,'exact eta one-fiftieth local and cumulative first tests')
    print('infinite-rule initial cases and slow-clearance paid first tests passed',flush=True)


def main():
    ctx.threads=1
    for x,orders in [(1,[4,12]),(27,[5,14,26,56]),(4098,[4]),(703,[20,50]),(837799,[20,50])]:
        source_identities(x,orders)
    clock_windows(False)
    clock_windows(True)
    graph_certificates()
    full_windows_and_gains()
    shifted_squares()
    balance_lower()
    thin_tests()
