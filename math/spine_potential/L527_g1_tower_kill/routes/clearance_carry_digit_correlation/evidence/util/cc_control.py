# Mutation controls: (a) law4 at modulus * 2 should fail generically (exact-defect structure);
# (b) law2 at modulus 3^(d+1) should fail generically.
def v2(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k
def anchors(x0, nsteps):
    xs = [x0]; x = x0
    for _ in range(nsteps):
        x = (3*x+1)//2 if x % 2 else x//2
        xs.append(x)
    A = []; k = 0
    while k < nsteps:
        if xs[k] % 2 == 1 and (k == 0 or xs[k-1] % 2 == 0):
            d = v2(xs[k]+1); e = k + d
            if e >= nsteps: break
            g = 0; j = e
            while j < nsteps and xs[j] % 2 == 0: g += 1; j += 1
            if j >= nsteps: break
            A.append((k, xs[k], d, g)); k = j
        else: k += 1
    return xs, A
fail4 = n4 = fail2 = n2 = 0
for seed in [27, 703, 26623, 626331, 837799]:
    xs, A = anchors(seed, 3000)
    for i in range(len(A)-2):
        r, xr, d, g = A[i]; r1, xr1, d1, g1 = A[i+1]; r2, xr2, d2, g2 = A[i+2]
        m = (xr+1)//2**d
        n4 += 1
        M = 2**(d1+g+g1+d2+1)   # one extra bit
        lhs = (3**(d1+d)*m) % M
        rhs = (-3**d1*(2**g-1) + 2**(d1+g) - 2**(d1+g+g1)) % M
        if lhs != rhs: fail4 += 1
        n2 += 1
        if (2**g*xr1 + 1) % 3**(d+1) != 0: fail2 += 1   # one extra 3-adic level
print("control law4 (+1 bit) fails:", fail4, "/", n4, "(fails everywhere: exact-defect structure, the pending one)")
print("control law2 (+1 trit) fails:", fail2, "/", n2, "(passes only where 3|m, i.e. previous gap even; no distributional claim -- sample is cycle-dominated)")
