"""Exact local mathematical helpers; failed obligations raise under python -O."""
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, log
from pathlib import Path
import json
import random
from flint import fmpz_mat, fmpq_mat

def require(condition, message="exact certificate obligation"):
    if not condition:
        raise ValueError(message)

REPO = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
R = Fraction(9, 8)
def Qmat(e, m, n):
    require(len(e) >= m + n, 'exact certificate obligation')
    return fmpz_mat([[e[i + j + 1] - e[i + j] for j in range(n)] for i in range(m)])

def independent(Q):
    T, rank = fmpq_mat(Q.transpose()).rref()
    pivots = []
    for i in range(rank):
        pivots.append(next((j for j in range(Q.nrows()) if T[i, j])))
    return (fmpz_mat([[Q[i, j] for j in range(Q.ncols())] for i in pivots]), pivots)

def gram(Q, saturated=False):
    A, pivots = independent(Q)
    rank = len(pivots)
    if not rank:
        return (0, 1, 1)
    G = int((A * A.transpose()).det())
    Gsat = None
    if saturated:
        H, T = Q.transpose().hnf(transform=True)
        zero = [i for i in range(Q.ncols()) if all((H[i, j] == 0 for j in range(Q.nrows())))]
        K = fmpz_mat([[T[i, j] for j in range(Q.ncols())] for i in zero]).lll()
        Gsat = int((K * K.transpose()).det()) if zero else 1
        require(G % Gsat == 0, 'exact certificate obligation')
        from math import isqrt
        require(isqrt(G // Gsat) ** 2 == G // Gsat, 'exact certificate obligation')
    return (rank, G, Gsat)

def native(g0, N, K):
    e = []
    gs = [g0]
    for _ in range(N):
        digit = -gs[-1] % 8
        if digit > K:
            break
        e.append(digit)
        gs.append((9 * gs[-1] + digit) // 8)
    return (e, gs)

def source(e):
    N = len(e)
    M = 8 ** N
    dep = sum((d * 8 ** i * 9 ** (N - 1 - i) for i, d in enumerate(e)))
    g = -dep * pow(9, -N, M) % M or M
    gs = [g]
    for d in e:
        require((9 * gs[-1] + d) % 8 == 0, 'exact certificate obligation')
        gs.append((9 * gs[-1] + d) // 8)
    return gs

def core():
    rows = []
    for g0 in (1, 137):
        e, gs = native(g0, 100, 7)
        require(all(((g + 7) * 8 ** j <= (g0 + 7) * 9 ** j for j, g in enumerate(gs))), 'exact certificate obligation')
        for m in range(2, 31):
            n = 2 * m
            Q = Qmat(e, m, n)
            A, pivots = independent(Q)
            f = [gs[j + 1] - gs[j] for j in range(n)]
            M = 8 ** m
            aa = [-8 ** i * pow(9, -i - 1, M) % M for i in range(m)]
            zm = [f[j] - sum((aa[i] * Q[i, j] for i in range(m))) for j in range(n)]
            require(all((v % M == 0 for v in zm)), 'exact certificate obligation')
            z = [int(v // M) for v in zm]
            Z = fmpz_mat([[A[i, j] for j in range(n)] for i in range(A.nrows())] + [z])
            G = int((A * A.transpose()).det())
            Gz = int((Z * Z.transpose()).det())
            require(Gz >= 0, 'exact certificate obligation')
            F = fmpz_mat([[gs[i + j + 1] - gs[i + j] for j in range(n)] for i in range(m + 1)])
            if A.nrows() == m:
                require(Gz == int((F * F.transpose()).det()), 'exact certificate obligation')
            if Gz:
                require(G * sum((v * v for v in f)) >= M * M, 'exact certificate obligation')
            Mp = 8 * M
            ap = [-8 ** i * pow(9, -i - 1, Mp) % Mp for i in range(m + 1)]
            cc = [(ap[i] - (aa[i] if i < m else 0)) // M for i in range(m + 1)]
            require(all((0 <= c <= 7 for c in cc)) and cc[-1] == 7, 'exact certificate obligation')
            Qp = Qmat(e, m + 1, n)
            zp = [(f[j] - sum((ap[i] * Qp[i, j] for i in range(m + 1)))) // Mp for j in range(n)]
            require(all((8 * zp[j] == z[j] - sum((cc[i] * Qp[i, j] for i in range(m + 1))) for j in range(n))), 'exact certificate obligation')
            rows.append(dict(g0=g0, m=m, n=n, rank=A.nrows(), gram=G, aug_gram=Gz, zmax=max(map(abs, z))))
    for e in ([0, 1, 1, 0], [0] * 8 + [1] + [0] * 3, [int(c) for c in '101110110101001']):
        gs = source(e)
        for m in range(1, len(e) // 2):
            n = len(e) - m
            Q = Qmat(e, m, n)
            A, _ = independent(Q)
            f = fmpq_mat([[gs[j + 1] - gs[j]] for j in range(n)])
            if A.nrows():
                Aq = fmpq_mat(A)
                pf = f - Aq.transpose() * (Aq * Aq.transpose()).solve(Aq * f)
            else:
                pf = f
            _, G, Gsat = gram(Q, True)
            pf2 = sum((Fraction(int(pf[j, 0].p), int(pf[j, 0].q)) ** 2 for j in range(n)))
            require(not pf2 or Gsat * pf2 >= 8 ** (2 * m), 'exact certificate obligation')
    ne, ng = native(-1, 30, 1)
    require(ne == [1] * 30 and ng == [-1] * 31, 'exact certificate obligation')
    return dict(eight_digit=rows, negative_control='g=-1,e=1^omega,f=0')

def circle_word(a, den, L, phase=0, left=0, width=None):
    width = a if width is None else width
    return [int((phase + j * a - left) % den < width) for j in range(L)]

def circle():
    rng = random.Random(40923)
    minor_max = {}
    for size in range(1, 10):
        largest = 0
        for _ in range(1000):
            A = []
            for i in range(size):
                start = rng.randrange(size)
                length = rng.randrange(size + 1)
                A.append([int((j - start) % size < length) for j in range(size)])
            det = abs(int(fmpz_mat(A).det()))
            require(det <= size, 'exact certificate obligation')
            largest = max(largest, det)
        minor_max[size] = largest
    rows = []
    for a, den in ((89, 144), (169, 408), (1, 1009), (503, 1009), (1008, 1009)):
        for phase in (0, 1, den - 1):
            for width in (a, max(1, den // 3)):
                e = circle_word(a, den, 601, phase, width=width)
                for m in (4, 10, 20, 40, 80, 200):
                    n = 2 * m
                    Q = Qmat(e, m, n)
                    rank, G, _ = gram(Q)
                    bound = rank ** 2 * 4 ** rank * comb(n, rank) if rank else 1
                    require(G <= bound, 'exact certificate obligation')
                    require(G <= max(1, m * m * 16 ** m), 'exact certificate obligation')
                    rows.append(dict(a=a, den=den, phase=phase, width=width, m=m, rank=rank, gram=G))
    return dict(circular_minors=minor_max, rotation_grams=rows)

def two_atom_certificate(e, m, n):
    """A height-one kernel vector for a two-atom Hankel matrix.

    Graph vertices outside [0,n) carry the fixed value zero. A component
    without outside vertices gives an alternating vector. Otherwise the
    m+1 by n incidence matrix is injective, hence n=m+1 and invertible;
    the constant-one right hand side gives a nonnegative 0/1 vector.
    """
    pos = [i for i, d in enumerate(e) if d]
    require(len(pos) <= 2 and n > m, 'exact certificate obligation')
    edges = []
    adj = {j: [] for j in range(n)}
    for i in range(m + 1):
        vertices = [a - i for a in pos]
        if len(vertices) == 1:
            vertices.append(-10 ** 9 - i)
        if not vertices:
            continue
        a, b = vertices
        edges.append((a, b))
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    seen = set()
    components = []
    for v in adj:
        if v in seen:
            continue
        comp = []
        todo = [v]
        seen.add(v)
        while todo:
            j = todo.pop()
            comp.append(j)
            for k in adj[j]:
                if k not in seen:
                    seen.add(k)
                    todo.append(k)
        components.append(comp)
    free = next((sorted(c) for c in components if all((0 <= j < n for j in c))), None)
    if free is not None:
        c = [0] * n
        for t, j in enumerate(free):
            c[j] = (-1) ** t
        label = 'alternating'
    else:
        require(n == m + 1, 'exact certificate obligation')
        values = {}
        for comp in components:
            outside = [j for j in comp if not 0 <= j < n]
            require(outside, 'exact certificate obligation')
            todo = outside[:]
            for j in outside:
                values[j] = 0
            while todo:
                j = todo.pop()
                for k in adj[j]:
                    value = 1 - values[j]
                    if k in values:
                        require(values[k] == value, 'exact certificate obligation')
                    else:
                        values[k] = value
                        todo.append(k)
        c = [values[j] for j in range(n)]
        label = 'nonnegative'
    require(any(c) and max(map(abs, c)) == 1, 'exact certificate obligation')
    require(all((sum((c[j] * (e[i + j + 1] - e[i + j]) for j in range(n))) == 0 for i in range(m))), 'exact certificate obligation')
    if label == 'alternating':
        require(sum((c[j] * (j + 1) for j in range(n))) != 0, 'exact certificate obligation')
    else:
        require(min(c) >= 0, 'exact certificate obligation')
    return (c, label)

def two_atoms():
    counts = {'alternating': 0, 'nonnegative': 0}
    fixtures = []
    for m in range(1, 21):
        for n in (m + 1, 2 * m + 1):
            N = m + n
            for pos in combinations(range(N), 2):
                e = [int(j in pos) for j in range(N)]
                c, label = two_atom_certificate(e, m, n)
                counts[label] += 1
                for complement in (0, 1):
                    tape = [d ^ complement for d in e]
                    gs = source(tape)
                    f = [gs[j + 1] - gs[j] for j in range(n)]
                    require(all((f[j + 1] > f[j] for j in range(n - 1))), 'exact certificate obligation')
                    pairing = sum((c[j] * f[j] for j in range(n)))
                    require(pairing and pairing % 8 ** m == 0, 'exact certificate obligation')
                    require(abs(pairing) <= sum(f), 'exact certificate obligation')
                    require(gs[n] - gs[0] >= 8 ** m, 'exact certificate obligation')
                if m in (1, 5, 20) and pos in ((0, N - 1), (m - 1, m + 1)):
                    fixtures.append(dict(m=m, n=n, pos=pos, c=c, label=label))
    return dict(counts=counts, fixtures=fixtures)

def multi_arc():
    rng = random.Random(40925)
    rows = []
    for arcs in (1, 2, 3):
        for _ in range(12):
            den = 1009
            a = rng.randrange(1, den)
            phase = rng.randrange(den)
            ends = sorted(rng.sample(range(den), 2 * arcs))
            e = [int(any((ends[2 * i] <= (phase + j * a) % den < ends[2 * i + 1] for i in range(arcs)))) for j in range(300)]
            for m in (5, 12, 30, 60, 100):
                n = (21 * m + 19) // 20
                rank, G, _ = gram(Qmat(e, m, n))
                bound = rank ** 2 * (4 * arcs * arcs) ** rank * comb(n, rank) if rank else 1
                require(G <= bound, 'exact certificate obligation')
                require(G <= n * n * (1 + 4 * arcs * arcs) ** n, 'exact certificate obligation')
                rows.append(dict(arcs=arcs, a=a, phase=phase, ends=ends, m=m, n=n, rank=rank, gram=G))
    require(37 ** 21 * 9 ** 42 < 8 ** 82, 'exact certificate obligation')
    return dict(rows=rows, margin='37^21*9^42 < 8^82')

def original_fixtures():
    count = 0
    scales = 0
    labels = []
    for a, gap, tail, minority in product((0, 1, 4, 12), (1, 2, 7, 16), (0, 1, 8), (0, 1)):
        b = a + gap
        N0 = b + 1 + tail
        e0 = [minority if i in (a, b) else 1 - minority for i in range(N0)]
        gs = source(e0)
        e = e0[:]
        while True:
            digit = -gs[-1] % 8
            if digit != 1 - minority:
                break
            e.append(digit)
            gs.append((9 * gs[-1] + digit) // 8)
        N = len(e)
        for m in range(1, (N - 1) // 2 + 1):
            n = N - m
            atoms = [int(d == minority) for d in e]
            c, kind = two_atom_certificate(atoms, m, n)
            f = [gs[j + 1] - gs[j] for j in range(n)]
            pairing = sum((v * w for v, w in zip(c, f)))
            require(pairing and pairing % 8 ** m == 0, 'exact certificate obligation')
            require(sum(f) >= 8 ** m, 'exact certificate obligation')
            scales += 1
        count += 1
        labels.append(dict(a=a, b=b, tail=tail, minority=minority, g0=gs[0], Nstar=N))
    root = REPO / Path('wiki/research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/overlap_filters/kernel_completion/evidence/assets')
    pool = json.loads((root / 'no000_sources.json').read_text())
    rng = random.Random(40926)
    selected = rng.sample(pool, 20)
    rows = []
    for item in selected:
        e, gs = native(item['g'], item['length'], 1)
        require(''.join(map(str, e)) == item['word'], 'exact certificate obligation')
        for m in range(2, (len(e) - 2) // 2 + 1):
            n = m + 2
            Q = Qmat(e, m, n)
            if Q.rank() != m:
                continue
            f = [gs[j + 1] - gs[j] for j in range(n)]
            M = 8 ** m
            aa = [-8 ** i * pow(9, -i - 1, M) % M for i in range(m)]
            z = [(f[j] - sum((aa[i] * Q[i, j] for i in range(m)))) // M for j in range(n)]
            require(all((f[j] - sum((aa[i] * Q[i, j] for i in range(m))) == M * z[j] for j in range(n))), 'exact certificate obligation')
            Z = fmpz_mat([[Q[i, j] for j in range(n)] for i in range(m)] + [z])
            F = fmpz_mat([[gs[i + j + 1] - gs[i + j] for j in range(n)] for i in range(m + 1)])
            Gz = int((Z * Z.transpose()).det())
            require(Gz == int((F * F.transpose()).det()), 'exact certificate obligation')
            B = Fraction(8 ** (m + n), (9 ** n - 8 ** n) * (gs[0] + 1) + 2 * n * 8 ** n)
            rows.append(dict(g0=gs[0], word=item['word'], m=m, n=n, aug_gram=Gz, B=str(B)))
    return dict(two_minority_count=count, two_minority_scales=scales, fixtures=labels, binary_grams=rows)

def three_atoms():
    rows=[]
    for word,c,g0,pair in [('0101100',[1,2,1,1],485496,360448),('1101000',[1,1,0,-1],1927743,168960)]:
        e=list(map(int,word));Q=Qmat(e,3,4)
        require(Q.rank()==3 and Q*fmpz_mat([[v] for v in c])==fmpz_mat(3,1))
        require(gcd(*c)==1)
        gs=source(e);require(gs[0]==g0)
        f=[gs[j+1]-gs[j] for j in range(4)]
        require(sum(v*w for v,w in zip(c,f))==pair)
        tails=[sum(c[j:]) for j in range(4)]
        if word=='0101100':require(max(map(abs,c))==2)
        else:require(min(tails)<0<max(tails))
        rows.append(dict(word=word,kernel=c,g0=g0,pairing=pair))
    return rows


def first_defect_projection():
    rng=random.Random(11880)
    fixtures=[]
    for period in (7,11,19,31):
        m=period-1
        residues={i*i%period for i in range(1,period)}
        e=[int(i%period in residues) for i in range(3*m)]
        e=e[:2*m]+[1-e[2*m]]+[rng.randrange(2) for _ in range(m-1)]
        fixtures.append((e,m))
    for digit in (0,1):fixtures.append(([0,1,1,0,digit,0],2))
    for digit in (0,1):
        fixtures.append(([int(v) for v in '101110110101001']+[digit]+[rng.randrange(2) for _ in range(9)],10))
    for m in (4,8,12):fixtures.append(([0]*(2*m)+[1]+[0]*(m-1),m))
    require(len(fixtures)==11)
    for e,m in fixtures:
        n=len(e)-m
        gs=source(e);Q=Qmat(e,m,n)
        require(Q.rank()==m)
        fw=[gs[j+1]-gs[j] for j in range(n)]
        fq=fmpq_mat([[v] for v in fw]);A=fmpq_mat(Q)
        pf=fq-A.transpose()*(A*A.transpose()).solve(A*fq)
        pp=[Fraction(int(pf[j,0].p),int(pf[j,0].q)) for j in range(n)]
        require(any(pp))
        H,T=Q.transpose().hnf(transform=True)
        require(H==T*Q.transpose() and abs(int(T.det()))==1)
        zero=[i for i in range(n) if all(H[i,j]==0 for j in range(m))]
        K=fmpz_mat([[T[i,j] for j in range(n)] for i in zero]).lll()
        require(K.rank()==n-m and Q*K.transpose()==fmpz_mat(m,n-m))
        cov2=int((K*K.transpose()).det())
        require(cov2*sum(v*v for v in pp)>=8**(2*m))
        aa=[(-8**i*pow(9,-i-1,8**m))%(8**m) for i in range(m)]
        numer=[fw[j]-sum(aa[i]*Q[i,j] for i in range(m)) for j in range(n)]
        require(all(v%8**m==0 for v in numer))
        z=[int(v//8**m) for v in numer]
        Z=fmpz_mat([[Q[i,j] for j in range(n)] for i in range(m)]+[z])
        F=fmpz_mat([[gs[i+j+1]-gs[i+j] for j in range(n)] for i in range(m+1)])
        require(int((Z*Z.transpose()).det())==int((F*F.transpose()).det())>0)
        for i in range(K.nrows()):
            c=[int(K[i,j]) for j in range(n)]
            pairing=sum(v*w for v,w in zip(c,fw))
            require(pairing%8**m==0 and pairing==sum(v*w for v,w in zip(c,pp)))
            if pairing:
                require(max(map(abs,c))*sum(map(abs,pp))>=8**m)
        require((9**n-8**n)*(gs[0]+1)+2*n*8**n>8**(m+n))
    return len(fixtures)


def uv_certificate(path):
    data=json.loads(path.read_text())
    bits=data['blocks'];m=data['m'];n=data['n']
    require(m==1200 and n==2400 and len(bits)==300 and set(bits)<={0,1})
    U=[0,0,1,1]*3;V=[0,0,1,0,1,1]*2
    e=sum((V if b else U for b in bits),[])
    require(len(e)==m+n)
    Q=Qmat(e,m,n)
    G=int((Q*Q.transpose()).det())
    require(G==data['gram'] and G>0)
    determinants=[]
    for item in data['minors']:
        cols=item['columns']
        require(len(cols)==m and len(set(cols))==m and all(0<=j<n for j in cols))
        C=fmpz_mat([[Q[i,j] for j in cols] for i in range(m)])
        value=int(C.det())
        require(value==item['determinant'] and value!=0)
        determinants.append(value)
    I=gcd(*determinants)
    require(I==data['index_upper']==236925)
    require(G*9**(4*m)>I**2*8**(6*m))
    gs=source(e)
    require(gs[0]==data['g0'] and gs[-1]==data['endpoint'])
    require((9**n-8**n)*(gs[0]+1)+2*n*8**n>8**(m+n))
    return dict(m=m,n=n,index_upper=I)
