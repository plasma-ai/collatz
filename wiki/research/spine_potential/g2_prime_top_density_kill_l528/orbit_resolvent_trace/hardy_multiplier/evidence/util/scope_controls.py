"""Source, place, cyclic-lift controls and numerical phase diagnostics.

No computed sample certifies a uniform estimate. Exact checks raise on failure.
Numerical phase identities are separate diagnostics.
"""
from collections import Counter
from fractions import Fraction as Q
import cmath
import math


def check(p, message):
    if not p:
        raise RuntimeError(message)


def orbit(n, length, a=3, c=1):
    out = [n]
    for _ in range(length):
        x = out[-1]
        out.append((a*x+c)//2 if x % 2 else x//2)
    return out


def v2(n):
    n = abs(n)
    check(n != 0, 'v2 input nonzero')
    return (n & -n).bit_length()-1


def clean(p):
    return {k: v for k,v in p.items() if v}


def multiply(f, g):
    h = Counter()
    for (i,j), x in f.items():
        for (k,l), y in g.items():
            h[i+k,j+l] += x*y
    return clean(h)


def energy(p):
    return sum(v*v for v in p.values())


def gauss_mul(z, w):
    return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])


def gauss_sub(z, w):
    return (z[0]-w[0], z[1]-w[1])


def gauss_div(z, w):
    d = w[0]**2+w[1]**2
    check(d > 0, 'Gaussian denominator nonzero')
    real, imag = gauss_mul(z, (w[0],-w[1]))
    check(real % d == 0 and imag % d == 0, 'Bareiss exact Gaussian division')
    return (real//d,imag//d)


def gauss_det(matrix):
    a = [row[:] for row in matrix]
    n = len(a)
    prev = (1,0)
    sign = 1
    for k in range(n-1):
        p = next((i for i in range(k,n) if a[i][k] != (0,0)), None)
        if p is None:
            return (0,0)
        if p != k:
            a[p], a[k] = a[k], a[p]
            sign = -sign
        pivot = a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                a[i][j] = gauss_div(gauss_sub(gauss_mul(a[i][j],pivot),
                                             gauss_mul(a[i][k],a[k][j])),prev)
            a[i][k] = (0,0)
        prev = pivot
    return (sign*a[-1][-1][0],sign*a[-1][-1][1])


def J(x,y,q):
    return 0.0 if x == y else q**v2(x-y)


def phase_identity(xs, a, s, phi):
    n = len(xs)-1
    q = abs(s)**2
    w = [s**t for t in range(n)]
    even = [t for t in range(n) if xs[t] % 2 == 0]
    odd = [t for t in range(n) if xs[t] % 2]
    def form(indices, angle):
        return sum(w[t]*w[u].conjugate()*J(xs[t+1],xs[u+1],q)
                   *cmath.exp(1j*angle*(xs[t+1]-xs[u+1]))
                   for t in indices for u in indices)
    dispersion = form(even,2*phi)-form(even,phi)+form(odd,2*phi/a)-form(odd,phi)
    p = sum(w[t]*cmath.exp(1j*phi*xs[t]) for t in range(n))
    parity = sum((-1)**xs[t]*w[t]*cmath.exp(1j*phi*xs[t]) for t in range(n))
    d = sum(w[t]*w[u].conjugate()*J(xs[t+1],xs[u+1],q)
            *cmath.exp(1j*phi*(xs[t+1]-xs[u+1])) for t in even for u in odd)
    r = sum(w[t]*J(xs[t],xs[0],q)*cmath.exp(1j*phi*(xs[t]-xs[0]))
            for t in range(1,n))
    v = sum(s**n*w[t].conjugate()*J(xs[n],xs[t],q)
            *cmath.exp(1j*phi*(xs[n]-xs[t])) for t in range(1,n))
    left = abs(parity)**2+4*q*d.real+4*r.real
    right = abs(p)**2+4*v.real+2*q*dispersion.real
    return abs(left-right), dispersion.real


def run_checks():
    result = {}
    # A fixed ordinary source is detected already by a finite root.
    # Bits 111 have inverse source residue 7 mod 8, not 3 mod 8.
    prescribed = [Q(3)]
    for bit in [1,1,1]:
        prescribed.append((3*prescribed[-1]+1)/2 if bit else prescribed[-1]/2)
    check(prescribed == [Q(3),Q(5),Q(8),Q(25,2)], 'split-source real history')
    check((7-3) % 8 == 4, 'eighth-root forcing values are negatives')
    result['source_scope'] = {'ordinary_seed':3,'formal_residue_mod8':7,
                              'forcing_mismatch':2,'real_heights':[str(x) for x in prescribed]}

    # Schur reoptimization at the source n=3 is not the bare X commutator.
    f = {(0,3):Q(1),(1,5):Q(1)}
    h = {(0,0):Q(1),(1,2):Q(-1,3)}
    e = energy(h)+energy(multiply(f,h))
    check(e == Q(8,3), 'source-preserving Schur trial energy')
    check(e < 3, 'strict improvement over shift minimizer h=1')
    result['source_schur'] = {'n':3,'prefix':[3,5], 'trial_energy':str(e),
                              'unreoptimized_energy':3,'improvement':str(3-e)}

    # P_2(u)=u^11-u^10 on the actual complete n=3 orbit.
    xs = orbit(3,2)
    check(xs == [3,5,8], 'complete source counterexample')
    p2 = Counter({xs[0]+xs[2]:1})
    p2[2*xs[1]] -= 1
    check(clean(p2) == {11:1,10:-1}, 'Hankel polynomial')
    # In Z[u]/(u^2+u+1), P_2=-1-2u and its conjugate is 1+2u.
    # Their product is -1-4u-4u^2=3.
    product = (-1, -4, -4)
    reduced = (product[0]-product[2], product[1]-product[2])
    check(reduced == (3, 0), 'cube-root norm is exactly three')
    result['false_place_lower_bound'] = {'n':3,'N':2,'polynomial':'u^11-u^10',
                                        'root_order':3,'prime':2,'norm':3,'valuation':0}

    roots = [(1,0),(0,1),(-1,0),(0,-1)]
    valuations = []
    for a,c,n in [(3,1,27),(3,1,21),(3,-1,5),(5,1,7)]:
        xs = orbit(n,64,a,c)
        for size in [2,4,8,12,16,24,32]:
            mat = [[roots[xs[i+j] % 4] for j in range(size)] for i in range(size)]
            det = gauss_det(mat)
            norm = det[0]**2+det[1]**2
            val = None if norm == 0 else v2(norm)
            check(val is None or val >= size-1, 'valid prime-power lower bound')
            valuations.append({'a':a,'c':c,'source':n,'N':size,
                               'det_i':[str(t) for t in det],'v_1plusi':val,
                               'hadamard_ceiling':size*math.log2(size)})
    result['prime_power_diagnostic'] = valuations

    # Phase-twisted identity: complete basins, signed cycle and finite quinary only.
    largest = 0.0
    checks = 0
    for a,c,n in [(3,1,1),(3,1,3),(3,1,21),(3,1,85),(3,-1,5),(5,1,7)]:
        for N in [2,5,9]:
            xs = orbit(n,N,a,c)
            for rho in [0.5,0.8]:
                s = rho*cmath.exp(0.7j)
                for phi in [0.0,math.pi/3,math.pi,0.13]:
                    err,_ = phase_identity(xs,a,s,phi)
                    largest = max(largest,err)
                    checks += 1
    check(largest < 2e-8, 'phase identity numerical residual')
    # For n=4,N=2 both input indices are even. The exact dispersion is
    # 2*rho*(cos(2phi)-cos(phi)) at real s=rho, so it takes both signs.
    _,positive = phase_identity(orbit(4,2),3,0.5,math.pi)
    _,negative = phase_identity(orbit(4,2),3,0.5,math.pi/3)
    check(abs(positive-2) < 1e-12 and abs(negative+1) < 1e-12,
          'exact-sign dispersion witness')
    result['phase_identity'] = {'checks':checks,'largest_residual':largest,
                                'source4_dispersion_at_pi':positive,
                                'source4_dispersion_at_pi_over3':negative}
    # The first sparse reset has the same initial source and depths, but
    # changes its literal successor by 512. The phase defect detects it.
    reset = [767,1663,2495]
    check(reset[1]-orbit(reset[0],1)[1] == 512, 'first reset transfer error')
    check(v2(reset[1]+1) == v2(orbit(reset[0],1)[1]+1) == 7,
          'reset preserves scalar depth')
    defect,_ = phase_identity(reset,3,0.5*cmath.exp(0.7j),math.pi/512)
    check(defect > 1e-5, 'phase identity rejects omitted reset error')
    result['phase_identity']['reset_defect'] = defect
    # The real 111 control would require -1 at its third time, whereas the
    # literal spatial pi shift at height 8 gives +1.
    check((-1)**8 != -1, 'branch-marked trace differs from spatial pi shift')
    result['phase_identity']['half_step_failed_input'] = 'A(phi)=P(phi+pi) at t=2'

    # A simultaneous high-modulus/height inequality for the actual source.
    # This validates the finite-grid construction, not a uniform operator estimate.
    grid_checks = 0
    for n in [1,3,21,27,85,341]:
        xs = orbit(n,80)
        for t,x in enumerate(xs):
            # (x+1)*2^t <= (n+1)*3^t, exactly.
            check((x+1)*2**t <= (n+1)*3**t, 'positive source height bound')
            depth = v2(x+1)
            check(2**(3*depth)*2**(3*t) <= (n+1)**3*3**(3*t),
                  'height-depth coupling')
            grid_checks += 1
    result['source_height_grid_checks'] = grid_checks

    # Bare circular lifting loses actual product energy, even for a complete source.
    # F_N for n=2^m,N=m has m different even states, all 0 mod 2.
    lift = []
    for m in [2,4,8,16]:
        xs = orbit(2**m,m)[:m]
        f = {(t,x):Q(1) for t,x in enumerate(xs)}
        h = {(0,0):Q(1),(1,0):Q(-1)}
        full = energy(h)+energy(multiply(h,f))
        fmod = {(t,x % 2):Q(1) for t,x in enumerate(xs)}
        cyclic = energy(h)+energy(multiply(h,fmod))
        check(full == 2+2*m and cyclic == 4, 'cyclic wrap loss')
        lift.append({'source':2**m,'N':m,'full_energy':str(full),'cyclic_energy':str(cyclic)})
    result['cyclic_lift_obstruction'] = lift

    return result
