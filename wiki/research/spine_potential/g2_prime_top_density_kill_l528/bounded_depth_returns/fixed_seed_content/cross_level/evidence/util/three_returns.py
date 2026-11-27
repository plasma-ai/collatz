"""Exact finite checks of three-return lattices and integer operations.

Finite orbit segments are controls. Large anisotropy parameters stay compact;
only the declared first member has its whole positive orbit replayed.
"""

from util.checks import require

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, log2

from util.content_bounds import data


def v2(n):
    n = abs(n)
    require(n, 'n')
    return (n & -n).bit_length() - 1


def bezout(a, b):
    aa, bb = abs(a), abs(b)
    old_r, r, old_s, s, old_t, t = aa, bb, 1, 0, 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r-q*r
        old_s, s = s, old_s-q*s
        old_t, t = t, old_t-q*t
    return old_r, old_s*(1 if a >= 0 else -1), old_t*(1 if b >= 0 else -1)


def lin(a, x, b, y):
    return a*x[0]+b*y[0], a*x[1]+b*y[1]


def det(x, y):
    return x[0]*y[1]-x[1]*y[0]


def norm(x):
    return x[0]**2+x[1]**2


def gauss(x, y):
    require(det(x, y), 'det(x, y)')
    for _ in range(10000):
        if norm(y) < norm(x):
            x, y = y, x
        denominator = norm(x)
        numerator = x[0]*y[0]+x[1]*y[1]
        mu = (2*numerator+denominator)//(2*denominator)
        if mu == 0:
            require(2*abs(numerator) <= denominator, '2 * abs(numerator) <= denominator')
            require(norm(x) <= norm(y), 'norm(x) <= norm(y)')
            return x, y
        y = lin(1, y, -mu, x)
    raise AssertionError("Gauss reduction failed to terminate")


def orbit(seed, base=3, sign=1, limit=500, stop_repeat=True):
    states = [seed]
    pref = [(1, 1, 0, 0)]
    bits = []
    seen = {seed}
    a, b, e, o = pref[0]
    z = seed
    for _ in range(limit):
        bit = int(z % 2 == 0)
        if bit:
            a *= base
            e *= base
            o += 1
            z = base*z//2
        else:
            e += sign*b
            z = (z+sign)//2
        b *= 2
        require(a*seed+e == b*z, 'a * seed + e == b * z')
        require(z >= 0, 'z >= 0')
        bits.append(str(bit))
        pref.append((a, b, e, o))
        states.append(z)
        if stop_repeat and z in seen:
            break
        seen.add(z)
    return states, pref, "".join(bits)


def aligned(pref, t, s, N):
    at, bt, et, _ = pref[t]
    aa, bb, ee, _ = pref[s]
    return aa*2**(N-s)-at*2**(N-t), ee*2**(N-s)-et*2**(N-t)


def phase_free(seed, states, pref, t, s, u, q):
    require(states[t] % q == states[s] % q == states[u] % q, 'states[t] % q == states[s] % q == states[u] % q')
    delta = states[s]-states[t]
    require(delta and u > s+v2(delta), 'delta and u > s + v2(delta)')
    x, y = aligned(pref,t,s,u), aligned(pref,t,u,u)
    D = det(x,y)
    # Exact rank/nonvanishing beyond the first mismatch.
    require(v2(x[0]) == u-s and y[0] % 2, 'v2(x[0]) == u - s and y[0] % 2')
    require(v2(D) == u+v2(delta), 'v2(D) == u + v2(delta)')
    require(D, 'D')
    a, alpha, beta = bezout(x[0],y[0])
    U = lin(alpha,x,beta,y)
    V = lin(-y[0]//a,x,x[0]//a,y)
    require(U[0] == a and V[0] == 0 and det(U,V) == D, 'U[0] == a and V[0] == 0 and (det(U, V) == D)')
    d = gcd(a,q)
    require(all(c % d == 0 for c in U), 'all((c % d == 0 for c in U))')
    require(all(c % q == 0 for c in V), 'all((c % q == 0 for c in V))')
    B1, B2 = tuple(c//d for c in U), tuple(c//q for c in V)
    new_D = det(B1,B2)
    require(D == q*d*new_D, 'D == q * d * new_D')
    require(v2(new_D) == u+v2(delta), 'v2(new_D) == u + v2(delta)')
    ev = [v[0]*seed+v[1] for v in (B1,B2)]
    require(all(e % 2**u == 0 for e in ev), 'all((e % 2 ** u == 0 for e in ev))')
    ideal = gcd(*[abs(e)//2**u for e in ev])
    kernel_scale = abs(new_D)//(2**u*ideal)
    require(abs(new_D) == 2**u*ideal*kernel_scale, 'abs(new_D) == 2 ** u * ideal * kernel_scale')
    kernel = (kernel_scale,-kernel_scale*seed)
    require(det(kernel,B2) % new_D == 0, 'det(kernel, B2) % new_D == 0')
    require(det(B1,kernel) % new_D == 0, 'det(B1, kernel) % new_D == 0')
    # Explicitly reduce the actual projected lattice, keeping zero evaluations.
    r1,r2 = gauss(B1,B2)
    require(abs(det(r1,r2)) == abs(new_D), 'abs(det(r1, r2)) == abs(new_D)')
    reduced = []
    for v in (r1,r2):
        value = v[0]*seed+v[1]
        content = gcd(*v)
        h = abs(v[0])+abs(v[1])
        row = dict(vector=list(v), height_bits=log2(h), zero=value == 0,
                   primitive_vector=[c//content for c in v])
        if value:
            require(value % 2**u == 0, 'value % 2 ** u == 0')
            require(abs(value) <= seed*h, 'abs(value) <= seed * h')
            require(2**u <= seed*h, '2 ** u <= seed * h')
            row.update(guaranteed_surplus=u-log2(h),
                       exact_precision=v2(value),
                       exact_surplus=v2(value)-log2(h),
                       primitive_guaranteed_surplus=u-v2(content)-log2(h//content),
                       primitive_exact_surplus=v2(value)-v2(content)-log2(h//content))
        reduced.append(row)
    # Complete odd saturation is calibrated separately; it is not silently
    # credited to the single-q projection. The odd first coordinate of y
    # makes the resulting lattice a single dyadic root congruence.
    M = u+v2(delta)
    root = (-y[1]*pow(y[0],-1,2**M)) % 2**M
    require((x[0]*root+x[1]) % 2**M == 0, '(x[0] * root + x[1]) % 2 ** M == 0')
    saturated = gauss((1,-root),(0,2**M))
    nonzero = [w for w in saturated if w[0]*seed+w[1]]
    zeros = [w for w in saturated if w[0]*seed+w[1] == 0]
    delta_u = states[u]-states[t]
    known_precision = u+min(v2(delta),v2(delta_u)) if delta_u else M
    require(all((w[0]*seed+w[1]) % 2**known_precision == 0 for w in saturated), 'all(((w[0] * seed + w[1]) % 2 ** known_precision == 0 for w in saturated))')
    for w in zeros:
        g = gcd(*w)
        primitive = (w[0]//g,w[1]//g)
        require(primitive in [(1,-seed),(-1,seed)], 'primitive in [(1, -seed), (-1, seed)]')
    saturation = dict(root_matches_seed=root == seed,precision=M,
                      actual_guaranteed_precision=known_precision,
                      zero_first=saturated[0][0]*seed+saturated[0][1] == 0,
                      kernel_multiplier_bound=2**v2(delta),
                      nonzero_scores=[known_precision-log2(abs(w[0])+abs(w[1])) for w in nonzero])
    return dict(seed=seed,t=t,s=s,u=u,q=q,phase_gcd=d,index_gain=q*d,
                first_pair_precision=s+v2(delta),determinant_v2=v2(new_D),
                determinant_bits=log2(abs(new_D)),evaluation_ideal=ideal,
                kernel_scale=kernel_scale,
                aspect_log2=(log2(norm(r2))-log2(norm(r1)))/2,
                reduced=reduced,complete_odd_saturation=saturation)


def phase_tests():
    rows = []
    rank_checks = 0
    for base, sign, seed, limit in [(3,1,28,500),(3,1,837800,600),
                                    (5,1,22,350)]:
        states,pref,bits = orbit(seed,base,sign,limit)
        # Rank valuation is checked for arbitrary triples, not just collisions.
        for t in range(min(8,len(states)-3)):
            for s in range(t+1,min(t+15,len(states)-2)):
                if states[s] == states[t]:
                    continue
                v = v2(states[s]-states[t])
                for u in {s+v+1,len(states)-1}:
                    if u >= len(states):
                        continue
                    x,y = aligned(pref,t,s,u),aligned(pref,t,u,u)
                    require(v2(det(x,y)) == u+v, 'v2(det(x, y)) == u + v')
                    rank_checks += 1
        for q in [5,7,11,13,15,25,35,45]:
            groups = defaultdict(list)
            for i,z in enumerate(states):
                if q in [15,45] and pref[i][3] < (1 if q == 15 else 2):
                    continue
                groups[z%q].append(i)
            candidates = []
            for indexes in groups.values():
                if len(indexes)<3:
                    continue
                t = indexes[0]
                ss = next((s for s in indexes[1:] if states[s] != states[t]),None)
                if ss is None:
                    continue
                eligible = [u for u in indexes if u>ss+v2(states[ss]-states[t])]
                if eligible:
                    candidates.append((t,ss,eligible[-1]))
            if candidates:
                t,s,u = max(candidates,key=lambda triple:triple[2]-triple[1])
                row = phase_free(seed,states,pref,t,s,u,q)
                row.update(base=base,sign=sign,orbit_prefix_length=len(bits))
                rows.append(row)
    # The 3x-1 cycle has zero evaluations and rank one; it is not excluded.
    states,pref,_ = orbit(4,3,-1,limit=12,stop_repeat=False)
    x,y = aligned(pref,0,3,9),aligned(pref,0,9,9)
    require(states[0] == states[3] == states[9] == 4, 'states[0] == states[3] == states[9] == 4')
    require(det(x,y) == 0 and x[0]*4+x[1] == y[0]*4+y[1] == 0, 'det(x, y) == 0 and x[0] * 4 + x[1] == y[0] * 4 + y[1] == 0')
    return dict(rank_checks=rank_checks,projected_lattices=rows,
                minus_cycle=dict(seed=4,triple=[0,3,9],rank_one=True,zero=True))


def merging_tests():
    # Replacing 100 by 001 increases the normalized deposit by one.
    a,b,e,o = data("100")
    aa,bb,ee,oo = data("001")
    require((a,b,o) == (aa,bb,oo) and ee-e == a, '(a, b, o) == (aa, bb, oo) and ee - e == a')
    local = []
    for z in [6,14,22,30,38,46]:
        orig,_,w = orbit(z,limit=3,stop_repeat=False)
        alt,_,v = orbit(z-1,limit=3,stop_repeat=False)
        require(w == "100" and v == "001" and orig[-1] == alt[-1], "w == '100' and v == '001' and (orig[-1] == alt[-1])")
        local.append(dict(z=z,smaller_z=z-1,merged_z=orig[-1]))
    # Any nonempty set of pairwise disjoint 100->001 swaps has distinct
    # source odd counts. Its largest denominator is unique in Q_3.
    selected = []
    p = "110100111010010010011100"
    sites = [i for i in range(len(p)-2) if p[i:i+3] == "100"]
    require(all(b-a>=3 for a,b in zip(sites,sites[1:])), 'all((b - a >= 3 for a, b in zip(sites, sites[1:])))')
    a,b,e,o = data(p)
    for mask in range(1,2**len(sites)):
        chosen = [sites[j] for j in range(len(sites)) if mask>>j&1]
        alt = list(p)
        shift = Fraction(0)
        for i in chosen:
            alt[i:i+3] = "001"
            shift += Fraction(2**i,3**p[:i].count("1"))
        aa,bb,ee,oo = data("".join(alt))
        require((aa,bb,oo) == (a,b,o), '(aa, bb, oo) == (a, b, o)')
        require(Fraction(ee-e,a) == shift, 'Fraction(ee - e, a) == shift')
        maximum = max(p[:i].count("1") for i in chosen)
        require(shift.denominator == 3**maximum, 'shift.denominator == 3 ** maximum')
        selected.append(dict(sites=chosen,shift=str(shift),denominator_exponent=maximum))
    # A single remote exchange 1 0^f <-> 0^f 1 closes its denominator
    # exactly when f has the prescribed triadic divisibility.
    remote = []
    for r in range(0,5):
        for f in [2,4,6,2*3**r,4*3**r]:
            p = "1"*r
            left,right = p+"1"+"0"*f,p+"0"*f+"1"
            a,b,e,o = data(left)
            aa,bb,ee,oo = data(right)
            require((a,b,o) == (aa,bb,oo), '(a, b, o) == (aa, bb, oo)')
            shift = Fraction(ee-e,a)
            exact = Fraction(2**r*(2**f-1),3**(r+1))
            require(shift == exact, 'shift == exact')
            require((shift.denominator == 1) == (f % (2*3**r) == 0), '(shift.denominator == 1) == (f % (2 * 3 ** r) == 0)')
            remote.append(dict(prefix_odd_count=r,zero_gap=f,
                               shift=str(shift),integer=shift.denominator == 1))
    controls = []
    for base,sign in [(3,-1),(5,1)]:
        for r in range(4):
            for f in [2,4,6,4*5**r]:
                left,right = "1"*r+"1"+"0"*f,"1"*r+"0"*f+"1"
                a,b,e,o = data(left,base,sign)
                aa,bb,ee,oo = data(right,base,sign)
                require((a,b,o) == (aa,bb,oo), '(a, b, o) == (aa, bb, oo)')
                shift = Fraction(ee-e,a)
                exact = Fraction(sign*2**r*(base-2)*(2**f-1),base**(r+1))
                require(shift == exact, 'shift == exact')
                if base == 5:
                    require((shift.denominator == 1) == (f % (4*5**r) == 0), '(shift.denominator == 1) == (f % (4 * 5 ** r) == 0)')
                    if shift.denominator == 1:
                        require(shift.numerator % 3 == 0, 'shift.numerator % 3 == 0')
                else:
                    require(shift < 0, 'shift < 0')
                controls.append(dict(base=base,sign=sign,r=r,f=f,shift=str(shift)))
    return dict(local_mergers=local,disjoint_swaps=selected,remote_swaps=remote,controls=controls)


def anisotropy_family():
    rows = []
    for m in [4,12,20,28,44,68]:
        # Compact Hensel lift of 4^j = -5 (mod 3^(2m)); j is chosen odd,
        # hence k=2j is 2 mod 4. Never materialize 2^k at large m.
        j,mod,period = 0,3,1
        for _ in range(1,2*m):
            mod *= 3
            j = next(j+c*period for c in range(3)
                     if pow(4,j+c*period,mod) == (-5)%mod)
            period *= 3
        if j % 2 == 0:
            j += period
        while 2*j < 3*m+2:
            j += 2*period
        k = 2*j
        a,b = 9**m,8**m
        aa,bb,ee,oo = data("110"*m)
        require((aa,bb,ee,oo) == (a,b,4*(a-b),2*m), '(aa, bb, ee, oo) == (a, b, 4 * (a - b), 2 * m)')
        require(gcd(a-b,ee) == a-b, 'gcd(a - b, ee) == a - b')
        require(pow(2,k,a) == a-5 and k%4 == 2, 'pow(2, k, a) == a - 5 and k % 4 == 2')
        require(a%5 == b%5 == 1, 'a % 5 == b % 5 == 1')
        A = a-b
        X = b//2
        B = 4*A//5
        require(A%5 == 0, 'A % 5 == 0')
        lower_aspect = Fraction(B,X)
        require(lower_aspect == Fraction(8,5)*(Fraction(9,8)**m-1), 'lower_aspect == Fraction(8, 5) * (Fraction(9, 8) ** m - 1)')
        if m >= 8:
            require(B>X, 'B > X')
        replayed = False
        if m == 4:
            seed = b*((2**k+5)//a)-4
            require(seed>=2 and seed%5 == 0, 'seed >= 2 and seed % 5 == 0')
            require(v2(seed+4) == 3*m, 'v2(seed + 4) == 3 * m')
            states,pref,bits = orbit(seed,limit=3*m+k+6,stop_repeat=False)
            require(bits[:3*m] == "110"*m, "bits[:3 * m] == '110' * m")
            require(states[3*m] == 2**k+1, 'states[3 * m] == 2 ** k + 1')
            require(bits[3*m:3*m+k] == "0"*k, "bits[3 * m:3 * m + k] == '0' * k")
            require(states[3*m+k] == 2, 'states[3 * m + k] == 2')
            require(states[-1] in [2,3], 'states[-1] in [2, 3]')
            for t in [0,1,3*m]:
                require(all(3*v2(states[t+h])-2*h <= 3*v2(states[t])
                           for h in range(len(states)-t)), 'all((3 * v2(states[t + h]) - 2 * h <= 3 * v2(states[t]) for h in range(len(states) - t)))')
            # Thereafter the exact 2,3 cycle has depth at most one, so
            # the checked pd inequalities certify the whole future.
            projection = phase_free(seed,states,pref,0,1,3*m,5)
            require(projection["index_gain"] == 5, "projection['index_gain'] == 5")
            replayed = True
        rows.append(dict(m=m,k=k,tail_length_is_symbolic=not replayed,
                         exact_modulus=a,full_positive_orbit_replayed=replayed,
                         depth_bound=2,aspect_lower=str(lower_aspect),
                         full_primitive_form=[1,4],full_primitive_precision=3*m,
                         aspect_lower_bits=log2(lower_aspect.numerator)-log2(lower_aspect.denominator)))
    return rows


def subset_tests():
    rows = []
    for seed,start in [(28,0),(28,20),(837800,0)]:
        states,pref,bits = orbit(seed,limit=600)
        indexes = [i for i,b in enumerate(bits) if b == "1"]
        bound = 1
        while 4**bound <= 2*seed*3**bound+2**bound:
            bound += 1
        require(len(indexes) >= bound, 'len(indexes) >= bound')
        total = sum(states[i] for i in indexes[:bound])
        require(2**bound > total+1, '2 ** bound > total + 1')
        require(all(Fraction(states[i],1) <= seed*Fraction(3,2)**j
                   for j,i in enumerate(indexes)), 'all((Fraction(states[i], 1) <= seed * Fraction(3, 2) ** j for j, i in enumerate(indexes)))')
        indexes = [i for i in indexes if i >= start]
        # Use equal-cardinality sums so a common affine word, not just an
        # all-one word, propagates the equality until its first failure.
        seen = {(0,0):0}
        collision = None
        for j,i in enumerate(indexes):
            updates = {}
            for (cardinality,total),mask in seen.items():
                key = cardinality+1,total+states[i]
                new_mask = mask | (1<<j)
                if key in seen:
                    collision = seen[key],new_mask
                    break
                updates[key] = new_mask
            if collision:
                break
            seen.update(updates)
        require(collision, 'collision')
        first,second = collision
        signed = [(indexes[j],int(bool(first>>j&1))-int(bool(second>>j&1)))
                  for j in range(len(indexes)) if bool(first>>j&1) != bool(second>>j&1)]
        require(sum(e for _,e in signed) == 0, 'sum((e for _, e in signed)) == 0')
        require(sum(e*states[i] for i,e in signed) == 0, 'sum((e * states[i] for i, e in signed)) == 0')
        require(len({states[i] for i,_ in signed}) == len(signed), 'len({states[i] for i, _ in signed}) == len(signed)')
        N = max(i for i,_ in signed)
        A = sum(e*pref[i][0]*2**(N-i) for i,e in signed)
        B = sum(e*pref[i][2]*2**(N-i) for i,e in signed)
        require(A % 2 and A*seed+B == 0, 'A % 2 and A * seed + B == 0')
        primitive = (A//abs(A),B//abs(A))
        require(primitive in [(1,-seed),(-1,seed)], 'primitive in [(1, -seed), (-1, seed)]')
        shifted = [sum(e*states[i+k] for i,e in signed)
                   for k in range(min(12,len(states)-N))]
        require(shifted[0] == shifted[1] == 0, 'shifted[0] == shifted[1] == 0')
        failure = next(k for k,z in enumerate(shifted) if z)
        require(failure >= 2, 'failure >= 2')
        # The first failed shift is a genuine nonzero form on the same seed.
        M = N+failure
        A2 = sum(e*pref[i+failure][0]*2**(M-i-failure) for i,e in signed)
        B2 = sum(e*pref[i+failure][2]*2**(M-i-failure) for i,e in signed)
        require(A2*seed+B2 == 2**M*shifted[failure], 'A2 * seed + B2 == 2 ** M * shifted[failure]')
        g = gcd(A2,B2)
        value = (A2*seed+B2)//g
        height = (abs(A2)+abs(B2))//g
        require(value and 2**v2(value) <= seed*height, 'value and 2 ** v2(value) <= seed * height')
        rows.append(dict(seed=seed,start_cut=start,unbalanced_collision_bound=bound,
                         odd_cuts_used=j+1,support=signed,
                         distinct_endpoints=True,zero_primitive=list(primitive),
                         apparent_zero_score=N-log2(seed+1),
                         shifted_sums=shifted,first_failure=failure,
                         first_nonzero_surplus=v2(value)-log2(height)))
    five_states,_,five_bits = orbit(22,5,1,limit=20)
    five_odds = [i for i,b in enumerate(five_bits) if b == "1"]
    require(five_states[five_odds[2]] == 70 > 22*Fraction(3,2)**2, 'five_states[five_odds[2]] == 70 > 22 * Fraction(3, 2) ** 2')
    return rows
