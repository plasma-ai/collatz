"""Exact first tests of a paid, state-dependent record discount.

For the full affine record forest S(n), put
 A_z = sum_(n<z,S(n)=z) kappa_n^2 W_n,
 W_z = 1 + max(0, A_z - 4/3).
At each record z every incoming source is discounted by
 lambda_z = max(0, 1 - 4/(3*A_z)).  Self-source z is born afterwards.
The original source measure remains 1/y^2 throughout.

Finite rational checks do not establish W_z/z^2 -> 0.
"""

from fractions import Fraction as F



def require(ok, text):
    if not ok:
        raise AssertionError(text)


def step(x, a=3, b=1):
    return (a*x+b)//2 if x & 1 else x//2


def direct_edge(n, a=3, b=1):
    x, o, m, carry = n, 0, 0, 0
    seen = set()
    while x <= n and x not in seen:
        seen.add(x)
        if x & 1:
            carry = a*carry + b*(1 << m)
            o += 1
        m += 1
        x = step(x, a, b)
    return (x, o, m, carry) if x > n else None


def forest(N, a=3, b=1):
    edges = [None]*(N+1)
    for n in range(1, N+1):
        if n & 1:
            z = step(n, a, b)
            edge = (z, 1, 1, b) if z > n else None
        else:
            x, o, m, carry = n//2, 0, 1, 0
            while x < n and edges[x] is not None:
                z, p, l, d = edges[x]
                carry = a**p*carry + (1 << m)*d
                o += p
                m += l
                x = z
            edge = (x, o, m, carry) if x > n else None
        edges[n] = edge
        if edge:
            z, o, m, carry = edge
            require((1 << m)*z == a**o*n + carry, 'full affine identity')
    return edges


def recurrence(N, a=3, b=1):
    edges = forest(N, a, b)
    arrivals = [F(0) for _ in range(N+1)]
    W = [F(0) for _ in range(N+1)]
    discounts = [F(0) for _ in range(N+1)]
    parents = [[] for _ in range(N+1)]
    for z in range(1, N+1):
        az = arrivals[z]
        W[z] = 1 + max(F(0), az-F(4, 3))
        discounts[z] = max(F(0), 1-F(4, 3)/az) if az else F(0)
        if edges[z]:
            v, o, m, carry = edges[z]
            if v <= N:
                k2 = F(a**(2*o), 1 << (2*m))
                arrivals[v] += k2*W[z]
                parents[v].append(z)
    return edges, arrivals, W, discounts, parents


def v3(n):
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def marked_check(N, edges, arrivals, W, discounts):
    # Full original source, clock, previous discount and record count.
    rows = {}
    incoming = {z: {} for z in range(1, N+1)}
    count = 0
    for z in range(1, N+1):
        old = incoming[z]
        az = sum((h*h*q for h, q, r in old.values()), F(0))
        require(az == arrivals[z], 'all-source marked arrivals')
        lam = discounts[z]
        removed = sum((h*h*q*(1-lam) for h, q, r in old.values()), F(0))
        require(removed == min(az, F(4, 3)), 'exact finite removal')
        require(F(4, 9)*removed <= F(16, 27), 'paid odd-edge demand')
        new = {y: (h, q*lam, r) for y, (h, q, r) in old.items()}
        new[z] = (F(1), F(1), 0)
        require(sum((h*h*q for h, q, r in new.values()), F(0)) == W[z],
                'marked sum equals nonlinear recurrence')
        count += len(new)
        if z in (2, 5, 8, 11, 17, 29, 44, 62, 71, 395, 4616):
            rows[str(z)] = {
                'arrival': str(az), 'W': str(W[z]), 'lambda': str(lam),
                'source_terms': {str(y): {'h': str(h), 'q': str(q), 'records': r}
                                 for y, (h, q, r) in new.items()},
            }
        if edges[z] and edges[z][0] <= N:
            v, o, m, carry = edges[z]
            k = F(3**o, 1 << m)
            for y, (h, q, r) in new.items():
                require(y not in incoming[v], 'source label unique in record family')
                incoming[v][y] = (h*k, q, r+1)
    return count, rows


def first_hit(y, endpoint, discounts, a=3, b=1):
    x, h, q, peak, records = y, F(1), F(1), y, 0
    seen = set()
    while x != endpoint:
        require(x not in seen, 'requested first hit precedes repeat')
        seen.add(x)
        h *= F(a if x & 1 else 1, 2)
        x = step(x, a, b)
        if x > peak:
            peak = x
            require(x < len(discounts), 'record inside exact computed interval')
            q *= discounts[x]
            records += 1
    return {'source': y, 'endpoint': endpoint, 'h': str(h), 'q': str(q),
            'physical_maximum': peak, 'records': records}


def certificate():
    N = 8192
    edges, arrivals, W, discounts, parents = recurrence(N)
    for n in range(1, min(N, 512)+1):
        require(edges[n] == direct_edge(n), 'forest equals complete physical path')
    marked_N = min(N, 1024)
    count, marked = marked_check(marked_N, edges, arrivals, W, discounts)
    shell_rows = []
    lo = 1
    while 2*lo-1 <= N:
        hi = 2*lo-1
        z = max(range(lo, hi+1), key=lambda x: W[x]/(x*x))
        shell_rows.append({'interval': [lo, hi], 'max_at': z,
                           'max_W_over_z2': str(W[z]/(z*z)),
                           'decimal': float(W[z]/(z*z)),
                           'reset_nodes': sum(arrivals[x] <= F(4, 3)
                                              for x in range(lo, hi+1))})
        lo *= 2
    fixtures = [first_hit(y, x, discounts) for y, x in
                [(19, 11), (56, 11), (27, 4616), (82, 4616), (171, 395)]]
    # Complete 011 guard, with two equal ternary valuations.
    n, z = 62, 71
    require(edges[n] == (z, 2, 3, 10), 'actual 011 record edge')
    require(v3(n+1) == v3(z+1) == 2, 'record valuation reset')
    Q = lambda x: F(x+1)*F(3, 2)**v3(x+1)
    excess = F(81, 64)*Q(n)-F(1, 3)-Q(z)
    require(excess > 0, 'valuation power majorant fails its induction')
    h = 51
    zp = 1 << h
    np = (8*zp-10)//9
    require(direct_edge(np) == (zp, 2, 3, 10), 'noncyclic power-of-two 011 guard')
    require(v3(np+1) == v3(zp+1) == 2, 'unbounded-family valuations')
    # Unweighted uniform W is false on actual long all-odd record words.
    odd_rows = []
    for k in range(1, 9):
        n, z = (1 << k)-1, 3**k-1
        if z <= N:
            lower = F(4, 15)+F(11, 15)*F(9, 4)**k
            require(W[z] >= lower, 'actual all-odd lower bound')
            odd_rows.append({'k': k, 'source': n, 'endpoint': z,
                             'lower': str(lower), 'W': str(W[z])})
    controls = {}
    for a, b, sources in [(3, -1, [1, 5, 17]), (5, 1, [1])]:
        ce, ca, cw, cl, cp = recurrence(256, a, b)
        cycs = []
        for y in sources:
            x, seen, trace = y, set(), []
            while x not in seen:
                seen.add(x)
                trace.append(x)
                x = step(x, a, b)
            maximum = max(trace)
            require(ce[maximum] is None, 'ordinary cycle has cemetery record maximum')
            cycs.append({'source': y, 'cycle': trace, 'maximum': maximum,
                         'W_at_maximum': str(cw[maximum])})
        controls[f'{a},{b}'] = cycs
    # For U(x)=2x+1 the corresponding paid endpoint cap is 1, not 4/3.
    affine_rows, w, z = [], F(1), 1
    for k in range(1, 9):
        z = 2*z+1
        w = 1+max(F(0), 4*w-1)
        require(w == 4**k, 'affine paid recurrence has surviving quadratic mass')
        affine_rows.append({'k': k, 'endpoint': z, 'W': str(w),
                            'W_over_z2': str(w/(z*z))})
    # The apparently nonlinear branch never activates at a genuine record:
    # its compulsory odd parent already supplies at least 9/4.
    U = [F(1) for _ in range(N+1)]
    for z in range(1, N+1):
        if z % 3 == 2:
            require(arrivals[z] >= F(9, 4), 'compulsory odd-parent floor')
            require(W[z] == arrivals[z]-F(1, 3), 'no clipping at a genuine record')
        else:
            require(arrivals[z] == 0 and W[z] == 1, 'only 2 mod 3 are record targets')
        require(F(11, 27)*U[z]+F(16, 27) <= W[z] <= U[z],
                'uniform comparison with the unaged record kernel')
        if edges[z] and edges[z][0] <= N:
            v, o, m, carry = edges[z]
            U[v] += F(3**(2*o), 1 << (2*m))*U[z]
    out = {'N': N, 'marked_coefficients': count, 'marked_fixtures': marked,
           'shells': shell_rows, 'first_hit_fixtures': fixtures,
           'valuation_majorant_failure': {'witness_n': 62, 'z': 71,
                                          'p1_C1_excess': str(excess),
                                          'power_two_source': np,
                                          'power_two_endpoint': zp},
           'all_odd_no_uniform_W': odd_rows, 'cycles': controls,
           'affine_control': affine_rows}
    return out
