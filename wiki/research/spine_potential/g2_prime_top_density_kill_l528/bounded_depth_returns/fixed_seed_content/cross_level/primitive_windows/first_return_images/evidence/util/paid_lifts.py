"""Exact paid-image first tests for shallow single-C and arbitrary C exits.

Author checks only. All sources are actual finite positive integer orbits.
The output reconstructs the full prefix rows, original prices and contents.
"""

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

from span_controls import history, need, quality, v2
from conductor_checks import ad, matrix_image_index


def xgcd(a, b):
    aa, bb = a, b
    x0, x1, y0, y1 = 1, 0, 0, 1
    while b:
        q, r = divmod(a, b)
        a, b = b, r
        x0, x1 = x1, x0-q*x1
        y0, y1 = y1, y0-q*y1
    need(x0*aa+y0*bb == a, "Bezout certificate")
    return a, x0, y0


def combine(H, T, S, v, j):
    rho = [2**(S-t) for t in range(S+1)]
    return tuple(sum(v[t]*rho[t]*H[T+t+j][1+i]
                     for t in range(S+1)) for i in (0, 1))


def block_with_endpoint(m, value, endpoint, base=3):
    """Solve sum 2^(m-j)*3^j*v_j=value with v_m=endpoint."""
    need(m >= 1 and (value-base**m*endpoint) % 2 == 0, "block parity")
    out = [0]*(m+1)
    out[m] = endpoint
    rhs = (value-base**m*endpoint)//2
    if m == 1:
        out[0] = rhs
    else:
        modulus = 2**(m-1)
        last = (rhs*pow(base**(m-1), -1, modulus)) % modulus
        if 2*last > modulus:
            last -= modulus
        out[m-1] = last
        out[0] = (rhs-base**(m-1)*last)//modulus
    need(sum(2**(m-j)*base**j*out[j] for j in range(m+1)) == value,
         "complete block lift")
    return out


def tilt_upper_constant(e, r):
    h = 3**(e-1)
    Delta = 3**(r+1)-2**(r+1)
    s_bound = 2*h*Delta
    d_y, d_D = Fraction(6*h, 2**e), Fraction(2**(r+2), Delta)
    b_y = Fraction(Delta, 2**(r+2))+Fraction(3**r, 2**(r+1))*d_y
    b_k = Fraction(1, 2*h*2**(r+1))
    b_D = Fraction(3**r, 2**(r+1))*d_D
    p_y = (Fraction(3**e, 2**e)+Fraction(1, 2))/2**(r+1)
    C_e = 0 if e == 1 else 2**(e-1)*(3**(e-1)+1)
    C_r = 0 if r == 1 else 2**(r-1)*(3**(r-1)+1)
    U_y = (2**(r+1)*(p_y*s_bound+(3**e+1)*b_y)
           +Fraction(s_bound, 2**e)+(3**r+1)*d_y
           +Fraction(2**(r+1)*C_e+C_r, 2))
    U_k = 2**(r+1)*(3**e+1)*b_k
    U_D = 2**(r+1)*(3**e+1)*b_D+(3**r+1)*d_D
    return max(U_y, U_k, U_D)


def short_lift(H, T, target_k, target_eval):
    """Complete paid lift to (A,eval)=(3*a_T*k,eval) on E^e C E^r C."""
    y, a, _ = H[T]
    e = v2(y)
    q = y//2**e
    u = H[T+e][0]
    w = H[T+e+1][0]
    need(w % 2 == 0, "single-C exit")
    r = v2(w)
    p = w//2**r
    S = e+1+r
    end = H[T+S][0]
    M, N = 2*u-1, 2*end-1
    Delta = 3**(r+1)-2**(r+1)
    c = gcd(M, N)
    need(c == gcd(N, Delta), "short-return conductor")
    need(target_eval % c == 0 and target_k % 2 == 1,
         "genuine target lies in the rectangular image")
    modulus = Delta//c
    if modulus == 1:
        t = 1
    else:
        t = ((-2*3**r*(target_eval//c))*pow(N//c, -1, modulus)) % modulus
        if t % 2 == 0:
            t -= modulus
    need(t % 2 == 1 and abs(t) <= modulus, "bounded odd pivot residue")
    # The admissible t are t0+2*(Delta/c)*Z. Center the INITIAL root scalar
    # s=k+2*3^(e-1)*t, rather than t. This is the paid tilted-norm lift.
    h = 3**(e-1)
    s0 = target_k+2*h*t
    period = 4*h*modulus
    nearest = (-s0+period//2)//period
    t += 2*modulus*nearest
    b = (N*t+2*3**r*target_eval)//Delta
    d = (-M*t-2**(r+2)*target_eval)//Delta
    need(Delta*b == N*t+2*3**r*target_eval and
         Delta*d == -M*t-2**(r+2)*target_eval, "exact integral endpoints")
    s = target_k+2*h*t
    need(abs(s) <= 2*h*modulus, "bounded odd root scalar after lift optimization")
    first = block_with_endpoint(e, p*s, b)
    second = block_with_endpoint(r, -q*s, d)
    v = first+second
    rho = [2**(S-j) for j in range(S+1)]
    B = sum(rho[j]*abs(v[j]) for j in range(S+1))
    need(all(x % 2 for x in (s, b, d, target_k)), "genuine parity")
    need(sum(v[j]*H[T+j][0] for j in range(S+1)) == 0,
         "complete earlier evaluated kernel")
    need(sum(v[j]*H[T+j+1][0] for j in range(S+1)) == target_eval,
         "normalized exact first-shift value")
    initial = combine(H, T, S, v, 0)
    z = H[0][0]
    need(initial == (a*s, -z*a*s), "source root retained")
    F = combine(H, T, S, v, 1)
    L = T+S+1
    need(F == (3*a*target_k, 2**L*target_eval-z*3*a*target_k),
         "both pulled-back coordinates")
    need(F[0] % 2, "odd leading coordinate")
    mu = Fraction(M, 2**(r+3)*h)
    tilted = y+abs(target_k)+abs(target_eval-mu*target_k)
    # The lower estimate holds for EVERY original preimage, not just this one.
    lower_constant = (2**e*3**r+3**r+2*h*(1+3**r)
                      +Fraction(3**(r+1)+Delta, 2**(r+2)))
    need(tilted <= lower_constant*B, "paid tilted-norm lower bound")
    upper_constant = tilt_upper_constant(e, r)
    need(B <= upper_constant*tilted, "explicit uniform tilted-norm upper bound")
    rec = dict(z=z, T=T, y=y, e=e, r=r, S=S, c=c, k=target_k,
               evaluation=target_eval, t=t, s=s, v=v, price=B, row=F)
    rec.update(mu=mu, tilted_size=tilted, price_ratio=Fraction(B, tilted),
               lower_constant=lower_constant, upper_constant=upper_constant)
    if target_eval:
        got = quality(z, F)
        need(got['content'] == gcd(3*a*target_k, target_eval), "entire content")
        need(got['precision'] == L+v2(target_eval), "no dyadic cancellation")
        need(got['Q'] <= z, "same-source integer consumer")
        rec.update(got)
    return rec


def short_tests():
    count = 0
    samples = []
    for z in tuple(range(2, 120))+(704, 77032, 63728128):
        H = history(z, 170)
        for T in (0, 1, 3, 7, 13, 24):
            y = H[T][0]
            if y % 2 or y == 0:
                continue
            e = v2(y)
            w = H[T+e+1][0]
            if w % 2:
                continue
            r = v2(w)
            if e+r > 16:
                continue
            c = gcd(2*H[T+e][0]-1, 3**(r+1)-2**(r+1))
            for k in (-3, 1, 5):
                for ell in (-2, 0, 1, 4):
                    rec = short_lift(H, T, k, c*ell)
                    count += 1
                    if len(samples) < 18 and ell:
                        samples.append(rec)
    return dict(paid_lifts=count, samples=samples)


def short_target_stress():
    rows = []
    for z, T in ((28, 0), (28, 5), (704, 24), (63728128, 233)):
        H = history(z, T+150)
        # Move only to an actually observed single-C return; keep the seed.
        while H[T][0] % 2 or H[T+v2(H[T][0])+1][0] % 2:
            T += 1
        y, a, _ = H[T]
        e = v2(y)
        r = v2(H[T+e+1][0])
        c = gcd(2*H[T+e][0]-1, 3**(r+1)-2**(r+1))
        L = T+e+r+2
        for extra in (0, 5, 20, 100):
            N = L+extra
            p = 2**N//z
            if p % 2 == 0:
                p -= 1
            if p <= 0:
                p = 1
            rec = short_lift(H, T, c*p, 3*a*c*2**extra)
            need(rec['primitive'] == (p, 2**N-z*p),
                 "all-scalar exact primitive direction in the complete image")
            need(rec['content'] == 3*a*c and rec['precision'] == N,
                 "full content and first failure on one paid target")
            rows.append(rec)
    # Broad targets test the tilt, including huge k with small initial root.
    for z in (2, 10, 28, 58, 154):
        H = history(z, 60)
        T = 0
        while H[T][0] % 2 or H[T+v2(H[T][0])+1][0] % 2:
            T += 1
        y = H[T][0]
        e = v2(y)
        r = v2(H[T+e+1][0])
        c = gcd(2*H[T+e][0]-1, 3**(r+1)-2**(r+1))
        for k in (-10**20+1, 1, 10**20+1):
            for value in (0, c, c*10**30):
                rows.append(short_lift(H, T, k, value))
    return dict(exact_paid_targets=len(rows), samples=rows)


def arbitrary_preimage_tests():
    count = 0
    for z in (2, 18, 34, 50, 66):
        H = history(z, 10)
        need(v2(z) == 1 and v2(H[2][0]) == 1, "actual ECEC fixture")
        q, p, e, r, S = z//2, H[2][0]//2, 1, 1, 3
        M, N = 2*H[1][0]-1, 2*H[3][0]-1
        mu = Fraction(M, 16)
        for s in range(-11, 12, 2):
            for b in range(-15, 16, 2):
                for d in range(-15, 16, 2):
                    v = [(p*s-3*b)//2, b, (-q*s-3*d)//2, d]
                    B = sum(2**(S-t)*abs(v[t]) for t in range(S+1))
                    k = s-2*(4*b+3*d)
                    E = -(M*b+N*d)//2
                    need(sum(v[t]*H[t][0] for t in range(S+1)) == 0,
                         "arbitrary genuine preimage kernel")
                    need(combine(H, 0, S, v, 1) == (3*k, 16*E-z*3*k),
                         "parametrization covers arbitrary preimages")
                    lower = Fraction(75, 4)
                    need(z+abs(k)+abs(E-mu*k) <= lower*B,
                         "universal lower norm estimate on arbitrary preimages")
                    count += 1
    return count


def paid_controls():
    short_count = long_count = 0
    samples = []
    for mult, beta, seeds in ((3, -1, (2, 6, 10, 14, 18, 30, 42)),
                              (5, 1, (4, 10, 16, 22, 34, 52, 82, 112))):
        for z in seeds:
            H = history(z, 90, mult, beta)
            if mult == 5:
                need(all(row[0] % 3 == 1 for row in H), "quinary shifted lattice")
            for T in range(16):
                y, a, _ = H[T]
                if y <= 0 or y % 2:
                    continue
                e = v2(y)
                u = H[T+e][0]
                w0 = H[T+e+1][0]
                if w0 > 0 and w0 % 2 == 0:
                    r = v2(w0)
                    q, p = y//2**e, w0//2**r
                    S = e+r+1
                    end = H[T+S][0]
                    M, N = (mult-1)*u-beta, (mult-1)*end-beta
                    Delta = mult**(r+1)-2**(r+1)
                    need(2**(r+1)*N-mult**r*M == beta*Delta,
                         "control shifted determinant")
                    for s, b, d in ((1, 1, 1), (-1, 3, -5), (3, -1, 7)):
                        coeff = (block_with_endpoint(e, beta*p*s, b, mult)
                                 +block_with_endpoint(r, -beta*q*s, d, mult))
                        need(combine(H, T, S, coeff, 0) == (a*s, -z*a*s),
                             "control source root with its signed deposit")
                        k0 = s-(mult-1)*mult**(e-1)*(2**(r+1)*b+mult**r*d)
                        E = -(M*b+N*d)//2
                        F = combine(H, T, S, coeff, 1)
                        need(F == (mult*a*k0, 2**(T+S+1)*E-z*mult*a*k0),
                             "control complete first-shift coordinates")
                        if E:
                            rec = quality(z, F)
                            need(rec['content'] == gcd(mult*a*k0, E),
                                 "control full content")
                            need(rec['Q'] <= z, "control nonzero integer consumer")
                        short_count += 1
                # Find the actual end of the first C run, when nonzero.
                S = e
                while S+T+2 < len(H) and H[T+S][0] % 2:
                    S += 1
                if S-e < 2 or S+T+1 >= len(H) or H[T+S][0] <= 0:
                    continue
                w = H[T+S][0]
                coeff = [0]*(S+1)
                coeff[S-2], coeff[S-1], coeff[S] = beta*w, -2*beta*w, 1
                need(combine(H, T, S, coeff, 0) == (a*mult**e, -z*a*mult**e),
                     "control CC-E exact initial source root")
                F = combine(H, T, S, coeff, 1)
                lead = mult*a*mult**e
                need(F == (lead, 2**(T+S)*(mult-2)*w-z*lead),
                     "quinary factor mult-2 remains in normalized evaluation")
                B = sum(2**(S-t)*abs(coeff[t]) for t in range(S+1))
                need(B == 1+8*w, "control original price")
                rec = quality(z, F)
                need(rec['content'] == gcd(lead, (mult-2)*w),
                     "control long-C full content")
                long_count += 1
                if len(samples) < 8:
                    samples.append(dict(mult=mult, beta=beta, z=z, T=T, w=w,
                                        price=B, row=F, **rec))
    fixed = history(0, 12, 3, -1)
    need(all(row[0] == 0 for row in fixed), "signed vanishing fixed point retained")
    need(all(row[2] == 0 for row in fixed), "signed fixed-point forms vanish at zero")
    signed = history(4, 30, 3, -1)
    quinary = history(4, 50, 5, 1)
    need([row[0] for row in signed] == [((4, 6, 9)[t % 3]) for t in range(31)],
         "signed positive cycle is reconstructed")
    need([row[0] for row in quinary] == [((4, 10, 25, 13, 7)[t % 5]) for t in range(51)],
         "quinary positive cycle is reconstructed in the shifted lattice")
    need(max(v2(row[0]) for row in signed+quinary) == 2,
         "periodic maximum-depth anchors are global pd")
    for m in range(1, 11):
        _, a, E = signed[3*m]
        C = Fraction(E, a)
        need(4+C == 4*Fraction(8, 9)**m, "exact vanishing signed prefactor numerator")
        _, a, E = quinary[5*m]
        C = Fraction(E, a)
        need(C >= 0 and 1 <= (4+C)/(1+C) <= 4,
             "quinary positive prefactor retains the consumer scale")
    return dict(short_cases=short_count, long_cases=long_count, cycle_controls=2,
                samples=samples)


def long_data(H, T):
    y, a, _ = H[T]
    need(y % 2 == 0, "positive-depth anchor")
    e = v2(y)
    q = y//2**e
    u = H[T+e][0]
    k = v2(u-1)
    need(k >= 2, "long C run")
    b, p, S = 2**k, 3**e, e+k
    w = H[T+S][0]
    need(w % 2 == 0 and b*w == p*q+b-1, "actual exit state")
    # Column generators after exactly eliminating the current-state coordinate.
    image_generators = [(6*b*a, q), (2*p*a, 1-w), (3*p*a, w//2)]
    c = gcd(4*3**(e-1)*q-1, b-1)
    index = 0
    for i, v in enumerate(image_generators):
        for vv in image_generators[:i]:
            index = gcd(index, v[0]*vv[1]-v[1]*vv[0])
    need(index == 3*a*c, "long-C complete index from three generators")
    if S <= 20:
        need(index == matrix_image_index(H, T, S), "independent saturated image")
    theta = (q*pow(2*b, -1, c)) % c if c > 1 else 0
    for A, ev in image_generators:
        need((ev-theta*(A//(3*a))) % c == 0, "exact image congruence")
    # W=2*col_(S-1)-col_(S-2) has current state one and price eight.
    # D-wW is the cheap genuine root, and must be evaluated after one shift.
    v = [0]*(S+1)
    v[S-2], v[S-1], v[S] = w, -2*w, 1
    need(sum(v[t]*H[T+t][0] for t in range(S+1)) == 0,
         "cheap CC-E root is in the complete kernel")
    need(sum(v[t]*H[T+t+1][0] for t in range(S+1)) == w//2,
         "positive first failure")
    z = H[0][0]
    initial = combine(H, T, S, v, 0)
    need(initial == (a*p, -z*a*p), "exact initial root multiplier")
    F = combine(H, T, S, v, 1)
    need(F == (3*a*p, 2**(T+S)*w-z*3*a*p), "cheap row full pullback")
    B = sum(2**(S-t)*abs(v[t]) for t in range(S+1))
    need(B == 1+8*w, "original price, including late support")
    rec = quality(z, F)
    need(rec['content'] == gcd(3*a*p, w), "cheap row all content")
    need(rec['precision'] == T+S+v2(w), "cheap row exact primitive precision")
    need(rec['Q'] <= z, "cheap row integer consumer")
    return dict(z=z, T=T, y=y, e=e, k=k, S=S, w=w, c=c, theta=theta,
                index=index, price=B, row=F, **rec)


def long_tests():
    count = 0
    extras = []
    samples = []
    for z in tuple(range(2, 250))+(704, 77032, 63728128):
        H = history(z, 200)
        for T in (0, 1, 3, 7, 13, 24):
            y = H[T][0]
            if y % 2:
                continue
            e = v2(y)
            u = H[T+e][0]
            if v2(u-1) < 2:
                continue
            rec = long_data(H, T)
            count += 1
            if rec['c'] % 3 == 0 and len(extras) < 12:
                extras.append(rec)
            if len(samples) < 15:
                samples.append(rec)
    # Every k can occur on an actual ordinary source; this is not H2 or DIV.
    large = []
    for k in (2, 4, 8, 16, 32, 64):
        b = 2**k
        q = pow(3, -1, b) % b
        if q % 2 == 0:
            q += b
        if ((3*q-1)//b) % 2 == 0:
            q += b
        z = 2*q
        H = history(z, k+10)
        need(v2(H[1][0]-1) == k, "exact arbitrary C length")
        large.append(long_data(H, 0))
    return dict(exact_image_and_price_cases=count, ternary_surplus_examples=extras,
                samples=samples, growing_C_controls=large)


def long_lift(H, T, target_k, target_eval):
    """Exact canonical minimum; within a depth-only factor of ALL preimages."""
    z = H[0][0]
    y, a, _ = H[T]
    e = v2(y)
    q, p, h = y//2**e, 3**e, 3**(e-1)
    C = T+e
    k = v2(H[C][0]-1)
    need(k >= 2, "long paid lift uses an actual CC exit")
    b, S = 2**k, e+k
    w = H[T+S][0]
    R, Z, Y = 4*h*q-1, 4*w-3, b-1
    c, aa, bb = xgcd(R, Z)
    need(c == gcd(R, Y), "same complete long-image conductor")
    theta = q*pow(2*b, -1, c) % c if c > 1 else 0
    need(target_k % 2 == 1 and (target_eval-theta*target_k) % c == 0,
         "long target satisfies genuine class and complete image congruence")
    x0 = target_k*pow(2*b, -1, h) % h if h > 1 else 0
    if 2*x0 > h:
        x0 -= h
    k10 = (target_k-2*b*x0)//h
    d0 = 1
    need(((1-w)*k10+Z*d0) % 2 == 0, "integral target reduction")
    rhs = target_eval-q*x0-((1-w)*k10+Z*d0)//2
    need(rhs % c == 0, "one-dimensional affine preimage exists")
    j0, t0 = aa*(rhs//c), bb*(rhs//c)
    xx = x0+h*j0
    dd = d0+2*t0
    vv = (k10-2*b*j0-3*dd)//2
    base = (xx, vv, dd)
    direction = (h*Z//c, -Y//c, -2*R//c)
    need(gcd(gcd(*direction[:2]), direction[2]) == 1, "primitive complete null direction")
    # Fix an integral lift of U in the initial E block.
    ue = [0]*e
    if e == 1:
        ue[0] = 1
    else:
        g, uu, vv = xgcd(2**(e-1), 3**(e-1))
        need(g == 1, "initial E block generates U integrally")
        ue[0], ue[-1] = uu, vv
    lam = sum(2**(e-t)*abs(ue[t]) for t in range(e))
    distortion = max(Fraction(lam*3**(e-1), 2), 7)

    def linear_cost_coordinates(xvd):
        x, v, d = xvd
        hh = 2*q*x+2*(w-1)*v+w*d
        return (x, v+hh, v+2*hh, d)

    constants = linear_cost_coordinates(base)
    slopes = linear_cost_coordinates(direction)
    candidates = {0}
    for const, slope in zip(constants, slopes):
        if slope:
            root = Fraction(-const, slope)
            floor = root.numerator//root.denominator
            candidates.update((floor, floor+1))

    def cost_at(t):
        vals = [constants[i]+t*slopes[i] for i in range(4)]
        return (lam*b*abs(vals[0])+4*abs(vals[1])+2*abs(vals[2])+abs(vals[3]))

    opt = min(candidates, key=lambda t: (cost_at(t), abs(t)))
    value = cost_at(opt)
    need(value <= cost_at(opt-1) and value <= cost_at(opt+1),
         "convex integer minimizer has no improving neighbor")
    x, v, d = [base[i]+opt*direction[i] for i in range(3)]
    hh = 2*q*x+2*(w-1)*v+w*d
    coeff = [0]*(S+1)
    for t, ui in enumerate(ue):
        coeff[t] = x*ui
    coeff[S-2], coeff[S-1], coeff[S] = v+hh, -v-2*hh, d
    need(sum(coeff[t]*H[T+t][0] for t in range(S+1)) == 0,
         "canonical paid lift initial kernel")
    need(sum(coeff[t]*H[T+t+1][0] for t in range(S+1)) == target_eval,
         "canonical paid lift exact next evaluation")
    F = combine(H, T, S, coeff, 1)
    L = T+S+1
    need(F == (3*a*target_k, 2**L*target_eval-z*3*a*target_k),
         "canonical paid lift complete output")
    B = sum(2**(S-t)*abs(coeff[t]) for t in range(S+1))
    need(B == value and d % 2 == 1, "exact original minimum canonical cost and genuineness")
    out = dict(z=z, T=T, y=y, e=e, k=k, w=w, c=c, theta=theta,
               target_k=target_k, evaluation=target_eval, coeff=coeff, price=B,
               primitive_null=direction, selected_parameter=opt, row=F,
               distortion_bound=distortion, universal_price_lower=Fraction(B, distortion))
    if target_eval:
        rec = quality(z, F)
        need(rec['content'] == gcd(3*a*target_k, target_eval), "long lift entire content")
        need(rec['precision'] == L+v2(target_eval), "long lift exact first-failure precision")
        out.update(rec)
    return out


def long_lift_tests():
    count = 0
    samples = []
    for z in tuple(range(2, 160))+(704, 77032, 63728128):
        H = history(z, 120)
        for T in (0, 3, 9):
            y = H[T][0]
            if y % 2:
                continue
            e = v2(y)
            u = H[T+e][0]
            k = v2(u-1)
            if k < 2:
                continue
            b, q = 2**k, y//2**e
            c = gcd(4*3**(e-1)*q-1, b-1)
            theta = q*pow(2*b, -1, c) % c if c > 1 else 0
            for target_k in (-11, 1, 123456789):
                for scale in (-2, 0, 1, 10**9):
                    ev = theta*target_k+c*scale
                    rec = long_lift(H, T, target_k, ev)
                    count += 1
                    if len(samples) < 15 or (len(samples) < 25 and c > 1):
                        samples.append(rec)
    # Check the depth-only distortion against arbitrary original coefficients.
    distortion_cases = 0
    for z in (14, 22, 54, 86, 118, 166, 190, 238):
        H = history(z, 50)
        e = v2(z)
        k = v2(H[e][0]-1)
        if k < 2:
            continue
        S, y = e+k, z
        C = [[H[t][0] for t in range(S+1)]]
        K = ad.saturated(C, S+1)
        # A fixed small cube is a finite check, not a claim of global coverage.
        from itertools import product
        for mix in product((-1, 0, 1), repeat=len(K)):
            v = [sum(mix[j]*K[j][t] for j in range(len(K))) for t in range(S+1)]
            if v[S] % 2 == 0:
                continue
            F = combine(H, 0, S, v, 1)
            E = sum(v[t]*H[t+1][0] for t in range(S+1))
            rec = long_lift(H, 0, F[0]//3, E)
            original_B = sum(2**(S-t)*abs(v[t]) for t in range(S+1))
            need(rec['price'] <= rec['distortion_bound']*original_B,
                 "canonical minimum versus arbitrary full-kernel price")
            if e == 1 and k == 2:
                # The four original columns already are the four generators.
                need(rec['price'] <= original_B, "exact global minimum in ECCE bank")
            distortion_cases += 1
    return dict(complete_paid_targets=count, arbitrary_preimage_distortion_cases=distortion_cases,
                samples=samples)


def higher_delay_checks():
    circuits = []
    for k in (3, 4, 6, 8, 12, 20):
        b = 2**k
        q = pow(3, -1, b) % b
        if ((3*q-1)//b) % 2 == 0:
            q += b
        z = 2*q
        H = history(z, k+20)
        e, S = 1, k+1
        need(v2(H[e][0]-1) == k, "exact boundary-circuit C run")
        w = H[S][0]
        for d in range(1, k-1):
            coeff = [0]*(S+1)
            coeff[S-d-2], coeff[S-d-1], coeff[S-d] = 1, -3, 2
            B = sum(2**(S-t)*abs(coeff[t]) for t in range(S+1))
            need(B == 12*2**d, "entire boundary-circuit price")
            for j in range(d+1):
                need(combine(H, 0, S, coeff, j) == (0, 0),
                     "discarded circuit has exact earlier complete zeros")
            F = combine(H, 0, S, coeff, d+1)
            E = sum(coeff[t]*H[t+d+1][0] for t in range(S+1))
            need(E == 2*w-1 and F[0] == 2**(d+2)*H[e][1],
                 "first boundary failure survives and has its source factor")
            need(F[0]*z+F[1] == 2**(S+d+1)*(2*w-1),
                 "complete first-failure normalization")
            prefix = H[S-1][1:]
            need(F == tuple(2**(d+2)*v for v in prefix),
                 "ternary boundary circuit is exactly a scaled ordinary prefix")
            rec = quality(z, F)
            prefix_rec = quality(z, prefix)
            need(rec['primitive'] == prefix_rec['primitive'] and
                 rec['precision'] == S-1 and
                 rec['content'] == 2**(d+2)*prefix_rec['content'],
                 "full content removes all apparent extra boundary precision")
            circuits.append(dict(z=z, C_run=k, d=d, S=S, price=B,
                                 row=F, evaluation=E, **rec))
    H = history(6, 12)
    coeff = [0, 1, -3, 2, 0]
    need(combine(H, 0, 4, coeff, 2) == (24, 48),
         "n=1 compression is false if reused unchanged for n=2")

    two_row_witnesses = []
    z, T, J = 28, 6, 2
    H = history(z, 30)
    for S, coeff, expected_price in ((6, [-1, 0, 0, -1, 0, 1, 1], 75),
                                      (7, [1, 2, -2, 4, -3, -1, -6, 5], 429)):
        for j in range(J):
            F = combine(H, T, S, coeff, j)
            need(F[0]*z+F[1] == 0, "two-row same-seed two-row constraints")
        F = combine(H, T, S, coeff, J)
        need(F[0] % 2 and F[0]*z+F[1] != 0, "two-row genuine first failure two")
        B = sum(2**(S-t)*abs(coeff[t]) for t in range(S+1))
        need(B == expected_price and coeff[0] != 0, "charged anchor-retaining price")
        shifted = quality(z, F)
        original = quality(z-1, (F[0], F[0]+F[1]))
        need(shifted['content'] == original['content'] == 3,
             "two-row full content unchanged by the integral source shift")
        expected_original = Fraction(32768, 2953) if S == 6 else Fraction(131072, 7871)
        need(original['Q'] == expected_original, "two-row quality in its original coordinate")
        two_row_witnesses.append(dict(z=z, T=T, S=S, price=B, coeff=coeff,
                              shifted=shifted, original=original))
    controls = 0
    for mult, beta, seeds in ((3, -1, range(2, 82)), (5, 1, range(4, 205, 3))):
        for z in seeds:
            H = history(z, 70, mult, beta)
            for T in range(7):
                if H[T][0] <= 0 or H[T][0] % 2:
                    continue
                e = v2(H[T][0])
                S = e
                while T+S+1 < len(H) and H[T+S][0] % 2:
                    S += 1
                if S-e < 3 or T+S+1 >= len(H) or H[T+S][0] <= 0:
                    continue
                for d in (1, S-e-2):
                    coeff = [0]*(S+1)
                    coeff[S-d-2], coeff[S-d-1], coeff[S-d] = 1, -3, 2
                    for j in range(d+1):
                        need(combine(H, T, S, coeff, j) == (0, 0),
                             "control boundary circuit retains all earlier zeros")
                    F = combine(H, T, S, coeff, d+1)
                    prefix = H[T+S-1][1:]
                    scale = 2**(d+1)*(mult-1)
                    shift = beta*(mult-3)*2**(T+S+d)
                    need(F == (scale*prefix[0], scale*prefix[1]+shift),
                         "signed/quinary exact scaled-prefix plus residual identity")
                    if mult == 3:
                        need(quality(z, F)['primitive'] == quality(z, prefix)['primitive'],
                             "signed ternary circuit also adds no primitive direction")
                    else:
                        need(shift != 0, "quinary residual constant is nonzero")
                    controls += 1
    return dict(boundary_circuit_cases=len(circuits), boundary_control_cases=controls,
                samples=circuits,
                reconstructed_two_row_witnesses=two_row_witnesses)


def main():
    (Path(__file__).resolve().parent.parent / 'output').mkdir(exist_ok=True)
    result = dict(short=short_tests(), long=long_tests(), targets=short_target_stress(),
                  arbitrary_preimages=arbitrary_preimage_tests(), controls=paid_controls(),
                  long_paid=long_lift_tests(), higher_delay=higher_delay_checks())
    path = Path(__file__).resolve().parent.parent / 'output' / 'paid_lifts.json'
    path.write_text(json.dumps(result, indent=2, default=str)+'\n')
    print(json.dumps(dict(short_paid_lifts=result['short']['paid_lifts'],
                          long_image_price_cases=result['long']['exact_image_and_price_cases'],
                          long_extra_ternary_cases=len(result['long']['ternary_surplus_examples']),
                          growing_C_controls=len(result['long']['growing_C_controls']),
                          paid_target_stress_cases=result['targets']['exact_paid_targets'],
                          arbitrary_preimages=result['arbitrary_preimages'],
                          controls={k: v for k, v in result['controls'].items()
                                    if k != 'samples'},
                          long_paid_targets=result['long_paid']['complete_paid_targets'],
                          full_kernel_distortion_tests=result['long_paid']['arbitrary_preimage_distortion_cases'],
                          boundary_circuit_cases=result['higher_delay']['boundary_circuit_cases'],
                          boundary_control_cases=result['higher_delay']['boundary_control_cases'],
                          two_row_witnesses=len(result['higher_delay']['reconstructed_two_row_witnesses']))))


if __name__ == '__main__':
    main()
