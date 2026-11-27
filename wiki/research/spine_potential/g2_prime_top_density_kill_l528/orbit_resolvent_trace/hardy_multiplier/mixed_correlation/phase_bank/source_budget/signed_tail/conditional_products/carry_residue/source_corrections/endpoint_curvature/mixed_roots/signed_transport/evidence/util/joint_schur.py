"""Exact joint-Schur, spatial descent and bi-adic first tests.

All source tests use original integer prefixes. The bi-adic enumeration
tests finite congruence consistency, not an infinite ordinary source.
"""
from fractions import Fraction as Q
from itertools import product
import sympy as S


def require(condition, message):
    if not condition:
        raise ValueError(message)


def step(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2


def orbit(n, N, a=3, c=1):
    xs = []
    for _ in range(N):
        xs.append(n)
        n = step(n, a, c)
    return xs


def gram(xs, p, root):
    N = len(xs)
    cs = [S.Integer(2 * N + 1)]
    for lag in range(1, p + 1):
        cs.append(S.expand(N - lag + sum(root ** ((xs[t + lag] - xs[t]) % 4)
                  for t in range(N - lag))) if lag < N else S.Integer(0))
    return S.Matrix(p + 1, p + 1,
                    lambda i, j: cs[i-j] if i >= j else S.conjugate(cs[j-i]))


def fit(G):
    if G.rows == 1:
        return G[0, 0], S.Matrix([1])
    z = G[1:, 1:].inv() * (-G[1:, 0])
    a = S.Matrix([1]).col_join(z)
    en = S.simplify((a.H * G * a)[0])
    require((en == S.simplify(G.det() / G[1:, 1:].det())), "scalar Schur determinant ratio")
    return en, a


def schur_tests():
    records = []
    for label, n, N, a, c in [
        ('cycle1', 1, 12, 3, 1), ('source19', 19, 10, 3, 1),
        ('source27_cut4', 27, 4, 3, 1), ('source27_cut6', 27, 6, 3, 1),
        ('ge_bin_complete', 61570880603, 42, 3, 1),
        ('three_step_complete', 106603, 24, 3, 1),
        ('eleven_step_complete', 924287004271, 44, 3, 1),
        ('signed_cycle5', 5, 12, 3, -1), ('native_five7', 7, 42, 5, 1),
    ]:
        xs = orbit(n, N + 1, a, c)
        p = 3
        G0, G1, G2 = (gram(v, p, S.I) for v in (xs[:N], xs[1:], xs))
        H = G2 - G1
        q = [S.Integer(2)] + [1 + S.I ** ((xs[l] - n) % 4) for l in range(1, p+1)]
        HQ = S.Matrix(p+1, p+1, lambda i,j: q[i-j] if i>=j else S.conjugate(q[j-i]))
        require((H == HQ), "exact check at source line 61")
        e0, h0 = fit(G0)
        e1, h1 = fit(G1)
        e2, h2 = fit(G2)
        trial = S.simplify((h1.H * G2 * h1)[0])
        r = (G2 * h1)[1:, 0]
        refund = S.simplify((r.H * G2[1:, 1:].inv() * r)[0])
        require((refund >= 0 and S.simplify(trial - refund - e2) == 0), "exact check at source line 68")
        require((S.simplify((h1.H * H * h1)[0]) == trial - e1), "exact check at source line 69")
        # The complete finite signed update uses the changing density G2.
        records.append(dict(label=label, N=N, p=p, spatial_root='i',
                            old=str(e0), shifted=str(e1), new=str(e2),
                            gradient=str(trial-e1), refund=str(refund),
                            unpaid=str(e2-e1)))

    # Optimization and integration: exact residual variance with real symbols
    # at four roots; no assertion that this quadrature is a Haar integral.
    xs = orbit(27, 6)
    matrices = [gram(xs, 2, root) for root in (1, S.I, -1, -S.I)]
    Gbar = sum(matrices, S.zeros(3)) / 4
    ebar, hbar = fit(Gbar)
    local = [fit(g) for g in matrices]
    meanopt = sum(e for e, h in local) / 4
    variance = S.simplify(sum(((hbar-h).H*g*(hbar-h))[0]
                     for g, (e,h) in zip(matrices, local))/4)
    require((S.simplify(ebar-meanopt-variance) == 0 and variance > 0), "exact check at source line 86")
    return dict(native=records, optimization_integration=dict(
        common_energy=str(ebar), mean_pointwise_energy=str(meanopt),
        full_weight_reconstruction=str(variance)))


def alias_test():
    # For N=1, the COMPLETE density is the constant 3 on every torus.
    # Lift columns 1, s*v, s*w are distinct on T^3, but v=w on gamma0.
    G_lift = S.eye(3)*3
    G_old = S.Matrix([[3,0,0],[0,3,3],[0,3,3]])
    G_native = S.eye(3)*3
    z = S.Matrix([0,1,-1])
    require((G_old.det() == 0 and G_lift.det() == G_native.det() == 27), "exact check at source line 99")
    require(((z.T*G_old*z)[0] == 0 and (z.T*G_native*z)[0] == 6), "exact check at source line 100")
    return dict(lift_det=27, identity_det=0, native_det=27,
                null_column_old_energy=0, null_column_native_energy=6,
                general_native_energy='2(2N+1)')


def finite_codes(p, q, offset, depth):
    """Every binary word of length 2k has a positive integral realization."""
    out=[]
    for k in range(1, depth+1):
        length=2*k
        mod=q**length
        pinv=pow(p**length, -1, mod)
        centers=set()
        minimum=None
        minword=None
        for bits in product((0,1), repeat=length):
            B=sum((offset+e)*p**(length-1-i)*q**i for i,e in enumerate(bits))
            r=(-B*pinv)%mod
            g=r if r else mod
            gs=[g]
            for e in bits:
                num=p*g+offset+e
                require((num%q == 0), "exact check at source line 123")
                h=num//q
                require((h>g>0), "exact check at source line 125")
                # Since e in {0,1} and q>1, h is the specified ceiling.
                require((h == -(-(p*g+offset)//q)), "exact check at source line 127")
                gs.append(h)
                g=h
            center=gs[k]
            centers.add(center%((p*q)**k))
            if minimum is None or center<minimum:
                minimum, minword=center,bits
        require((len(centers)==4**k), "exact check at source line 134")
        out.append(dict(k=k, words=4**k, distinct_middle_classes=len(centers),
                        least_positive_middle=minimum,
                        normalized_minimum=str(Q(minimum*q**k,p**k)),
                        minimizing_word=''.join(map(str,minword))))
    return out


def ge_pure_dictionary():
    # An integer TRANSLATION cannot remove -9, but an integer SCALING can.
    count=0
    for g in range(1,300001):
        h=115*g-9
        require(h%115==106, 'GE invariant positive lattice')
        require((g%128 in (19,88))==(h%128 in (0,127)), 'GE pure-map guard')
        if g%128 not in (19,88):
            continue
        e=0 if g%128==19 else 1
        gp=(243*g-9+e)//128
        hp=(243*h+115*e)//128
        require(hp==115*gp-9, 'GE affine conjugacy')
        require(hp==-(-243*h//128), 'GE pure ceiling')
        require(hp%115==106, 'GE lattice is invariant')
        count+=1
    xs=orbit(61570880603,43)
    interior=[]
    for t in range(7,43,7):
        x=xs[t]
        if (x+5)%36:
            break
        g=(x+5)//36
        h=115*g-9
        interior.append(dict(time=t,x=x,g=g,h=h,allowed=h%128 in (0,127)))
    for left,right in zip(interior,interior[1:]):
        require(right['h']==-(-243*left['h']//128), 'complete original GE fixture')
    return dict(allowed_rows_checked=count,
                dictionary='h=115g-9=(115x+251)/36 at interior block starts',
                pure_map='ceil(243h/128), residues {0,127}, h=106 mod 115',
                original_fixture=interior)


def collect():
    result=dict(schur=schur_tests(), alias=alias_test(), ge_pure=ge_pure_dictionary(), biadic={
        '9_over_8':finite_codes(9,8,0,7),
        '2187_over_2048':finite_codes(2187,2048,0,4),
        '243_over_128_offset_minus9':finite_codes(243,128,-9,4),
    })
    return result
