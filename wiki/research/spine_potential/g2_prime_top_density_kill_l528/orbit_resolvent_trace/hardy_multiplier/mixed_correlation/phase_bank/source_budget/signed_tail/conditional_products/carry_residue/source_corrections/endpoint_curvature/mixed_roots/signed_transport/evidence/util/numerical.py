"""Exploratory integrations, not certificates of signs or infinite bounds.

Every sample is on one fixed original source. Spatial exponents are reduced
as exact integers before float conversion. The general formulas are proved
on the claim pages. These diagnostics check finite implementations only.
"""
import numpy as np
from arithmetic import orbit
from exact_checks import require

CHECKER = None


def phases(xs, K, seed=113, grid=False):
    if grid:
        den = K
        ks = list(range(K))
    else:
        den = 2 ** 64
        ks = [int(k) for k in np.random.default_rng(seed).integers(0, den, K, dtype=np.uint64)]
    return np.exp(2j * np.pi * np.array([[k * x % den / den for x in xs] for k in ks]))

def correlations(z, p):
    N = z.shape[1]
    c = np.zeros((len(z), p + 1), complex)
    c[:, 0] = 2 * N + 1
    for k in range(1, min(p + 1, N)):
        c[:, k] = N - k + np.sum(z[:, k:] * z[:, :-k].conj(), axis=1)
    return c

def levinson(c, Ps):
    K, pp = c.shape
    a = np.ones((K, 1), complex)
    eps = c[:, 0].real.copy()
    out = {}
    if 0 in Ps:
        out[0] = eps.copy()
    for p in range(1, pp):
        v = c[:, p].copy()
        if p > 1:
            v += np.sum(a[:, 1:] * c[:, p - 1:0:-1], axis=1)
        kappa = -v / eps
        require(CHECKER, 'prediction numerical check 44', np.max(np.abs(kappa)) < 1 + 1e-10)
        aa = np.zeros((K, p + 1), complex)
        aa[:, 0] = 1
        aa[:, p] = kappa
        if p > 1:
            aa[:, 1:p] = a[:, 1:] + kappa[:, None] * a[:, 1:][:, ::-1].conj()
        a = aa
        eps *= 1 - np.abs(kappa) ** 2
        require(CHECKER, 'prediction numerical check 52', np.min(eps) > 0)
        if p in Ps:
            out[p] = eps.copy()
        if p in [1, 2, 5, 13]:
            for row in [0, min(7, K - 1)]:
                T = np.array([[c[row, i - j] if i >= j else c[row, j - i].conjugate() for j in range(p + 1)] for i in range(p + 1)])
                sol = np.linalg.solve(T[1:, 1:], -T[1:, 0])
                direct = float((T[0, 0] + T[0, 1:] @ sol).real)
                require(CHECKER, 'prediction numerical check 62', abs(direct - eps[row]) < 1e-08)
    return out

def density(z, S):
    N = z.shape[1]
    F = np.fft.fft(z, n=S, axis=1)
    D = np.fft.fft(np.ones(N), n=S)
    return 1 + np.abs(F) ** 2 + np.abs(D[None, :]) ** 2

def test(n, Ns, a=3, c=1, K=1024, S=2048, grid=False, pmax=256):
    xx = orbit(n, max(Ns), a, c)
    z = phases(xx, K, grid=grid)
    out = []
    old = None
    for N in Ns:
        pp = sorted(set([0, 1, 2, 7, N - 1, 2 * N, pmax]))
        corr = correlations(z[:, :N], max(pp))
        pred = levinson(corr, pp)
        b = density(z[:, :N], S)
        logb = np.log(b)
        W = float(logb.mean())
        E = float(np.exp(W))
        rec = {'N': N, 'W': W, 'lex_inf_energy': E, 'prediction': {p: {'lex_energy': float(np.exp(np.log(e).mean())), 'h0_one_energy': float(e.mean()), 'gain': float(np.log(2 * N + 1) - np.log(e).mean())} for p, e in pred.items()}}
        require(CHECKER, 'prediction numerical check 91', all((np.log(e).mean() + 1e-07 >= W for e in pred.values())))
        if old is not None:
            A, oldb, oldW = old
            r = b / oldb
            meanr = float(r.mean())
            oldE = float(np.exp(oldW))
            grad = oldE * (meanr - 1)
            refund = oldE * (meanr - np.exp(W - oldW))
            rec['optimal_update'] = {'A': A, 'gradient': grad, 'refund': float(refund), 'unpaid': E - oldE, 'error': float(abs(grad - refund - E + oldE)), 'mean_h': float((r - 1 - np.log(r)).mean())}
            require(CHECKER, 'prediction numerical check 103', refund > -1e-09)
        out.append(rec)
        old = (N, b, W)
    return {'source': n, 'a': a, 'c': c, 'samples': K, 'time_grid': S, 'rows': out}

def values(xs, cuts, samples=512, S=1024, monte=False):
    if monte:
        rng = np.random.default_rng(103)
        ks = [int(k) for k in rng.integers(0, 2 ** 64, size=samples, dtype=np.uint64)]
        phase = np.array([[k * x % 2 ** 64 / 2 ** 64 for x in xs] for k in ks])
    else:
        phase = np.array([[k * x % samples / samples for x in xs] for k in range(samples)])
    uxs = np.exp(2j * np.pi * phase)
    un = uxs[:, :1]
    s = np.exp(2j * np.pi * np.arange(S) / S)[None, :]
    F = np.zeros((samples, S), dtype=complex)
    D = np.zeros((1, S), dtype=complex)
    wF = F.copy()
    wD = F.copy()
    b = np.ones((samples, S))
    source_sum = np.zeros(samples)
    cov_sum = np.zeros(samples)
    combined_sum = np.zeros(samples)
    out = {}
    for j, x in enumerate(xs):
        oldF, oldD, oldb = (F, D, b)
        wf_prev, wd_prev = (wF, wD)
        wF, wD = (oldF / oldb, oldD / oldb)
        F = oldF + s ** j * uxs[:, j:j + 1]
        D = oldD + s ** j
        b = 1 + np.abs(F) ** 2 + np.abs(D) ** 2
        r = b / oldb
        H = (r - 1 - np.log(r)).mean(axis=1)
        E = (2 / oldb).mean(axis=1)
        PF, PD = (F - un, D - 1)
        T = (2 * np.real(np.conj(wF) * (PF - oldF) + np.conj(wD) * (PD - oldD))).mean(axis=1)
        source = (2 * np.real(np.conj(wF) * un + np.conj(wD))).mean(axis=1)
        B = (2 * np.real(np.conj(wF) * F + np.conj(wD) * D)).mean(axis=1)
        Q = np.zeros(samples) if j == 0 else (2 * np.real(np.conj(wF) * PF + np.conj(wD) * PD - np.conj(wf_prev) * oldF - np.conj(wd_prev) * oldD)).mean(axis=1)
        source_sum += source
        cov_sum += Q
        combined_sum += T + E - H - Q
        W = np.log(b).mean(axis=1)
        require(CHECKER, 'transport numerical check 49', np.max(np.abs(source_sum - (B - cov_sum))) < 1e-09)
        require(CHECKER, 'transport numerical check 50', np.max(np.abs(W - (B + combined_sum))) < 1e-09)
        require(CHECKER, 'transport numerical check 51', np.max(np.abs(B)) < 2 + np.sqrt(2) + 1e-09)
        if j + 1 in cuts:
            out[j + 1] = {'W': float(W.mean()), 'boundary': float(B.mean()), 'signed_sum': float(combined_sum.mean()), 'last_signed_increment': float((T + E - H - Q).mean()), 'source_sum': float(source_sum.mean()), 'transport_variation_sum': float(cov_sum.mean()), 'identity_error': float(np.max(np.abs(W - (B + combined_sum))))}
    return out

def fields(ys, m, S, V):
    th = 2 * np.pi * np.arange(S) / S
    ph = 2 * np.pi * np.arange(V) / V
    s = np.exp(1j * th)[:, None]
    v = np.exp(1j * ph)[None, :]
    N = len(ys)
    D = sum((s ** t for t in range(N))) * np.ones_like(v)
    groups = {}
    for t, y in enumerate(ys):
        groups.setdefault(y % m, []).append((t, y // m))
    U = np.zeros((S, V))
    A = np.zeros((S, V), dtype=complex)
    for r, items in groups.items():
        P = sum((s ** t * v ** z for t, z in items))
        U += np.abs(P) ** 2
        if r == 0:
            A = P
    return (U, D, A)

def quantities(ys, m, S=512, V=256):
    U, D, A = fields(ys, m, S, V)
    b = 1 + U + np.abs(D) ** 2
    c = np.conj(D) * A
    beta = (b + np.sqrt(np.maximum(b * b - 4 * np.abs(c) ** 2, 0))) / 2
    LW = np.mean(np.log(b))
    LH = np.mean(np.log(b - 2 * c.real))
    J = np.mean(np.log(b / beta))
    R = 2 * np.mean(np.log(np.abs(1 - c / beta)))
    Psi = -2 * np.mean((c / beta).real)
    return (dict(LW=LW, LH=LH, J=J, R=R, Psi=Psi, B=LH - LW, chk=LH - LW - (-J + R)), b)


def rooted_window(n,A,B,m):
    xs=orbit(n,B+2)
    out=[]
    for S,V in [(512,256),(1024,512)]:
        qa,ba=quantities([x+1 for x in xs[:A]],m,S,V)
        qb,bb=quantities([x+1 for x in xs[:B]],m,S,V)
        r=bb/ba
        require(CHECKER,f'rooted original density identity {(n,A,B,m,S,V)}',
                abs(qa['chk'])<1e-8 and abs(qb['chk'])<1e-8)
        out.append(dict(time_grid=S,spatial_grid=V,A=qa,B=qb,
                        delta_W=qb['LW']-qa['LW'],gradient=float((r-1).mean()),
                        full_curvature=float((r-1-np.log(r)).mean())))
    return out


def collect(checker,quick=False):
    global CHECKER
    CHECKER=checker
    samples=256 if quick else 1024
    ans={name:test(n,Ns,a,c,K=samples,S=2048,grid=grid,pmax=128)
         for name,n,Ns,a,c,grid in [
             ('cycle1',1,[2,4,8,16,32,64],3,1,True),
             ('source27',27,[4,6,14,28],3,1,False),
             ('source10',10,[4,5],3,1,True),
             ('minus5',5,[3,6,12,24],3,-1,True),
             ('five7',7,[7,14,28,42],5,1,False)]}
    ans['ge_bin']=test(61570880603,[7,14,21,28,35,42],K=512 if quick else 2048,S=2048,pmax=256)
    ans['thirds']=test(106603,list(range(3,25,3)),K=256 if quick else 512,S=2048,pmax=256)
    ans['elevenths']=test(924287004271,[11,22,33,44],K=256 if quick else 512,S=2048,pmax=256)
    ans['ibp']={name:values(orbit(n,max(cuts)),cuts,samples=256 if quick else K,S=S,monte=mc)
                for name,n,cuts,K,S,mc in [
                    ('cycle1',1,[2,4,6,8,16,32],128,4096,False),
                    ('source27',27,[4,6],1024,1024,False),
                    ('source10',10,[4,5],512,1024,False),
                    ('ge_bin',61570880603,[7,14,21,28,35,42],1024,512,True)]}
    ans['rooted_windows']={'source27_m32':rooted_window(27,4,6,32),
                           'source10_m2':rooted_window(10,4,5,2)}
    return ans
