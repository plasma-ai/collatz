# Does the both-sides exponent swap k^15 (k+1)^24 >= s^15 2^{24 v_s} ever fail on a
# funded pair?  Search funded pairs (any positive s, k; not only orbit pairs).
def v2(n):
    c = 0
    while n % 2 == 0:
        n //= 2; c += 1
    return c
def v(x): return v2(x + 1)
def phi_ge(k, s):
    a, b = k ** 24, s ** 24
    vk, vs = v(k), v(s)
    if vk >= vs: a <<= 15 * (vk - vs)
    else: b <<= 15 * (vs - vk)
    return a >= b
fails_both = fails_rhs = fails_lhs = 0
n_f = 0
for s in range(1, 3000):
    for k in range(1, 3000):
        if phi_ge(k, s):
            n_f += 1
            if not (k ** 15 * (k + 1) ** 24 >= s ** 15 * (1 << (24 * v(s)))):
                fails_both += 1
                if fails_both <= 3: print("both-swap fails at s, k =", s, k, "v_s", v(s), "v_k", v(k))
            if not (k ** 24 * (k + 1) ** 15 >= s ** 15 * (1 << (24 * v(s)))):
                fails_rhs += 1
                if fails_rhs <= 3: print("rhs-swap fails at s, k =", s, k, "v_s", v(s), "v_k", v(k))
            if not (k ** 15 * (k + 1) ** 24 >= s ** 24 * (1 << (15 * v(s)))):
                fails_lhs += 1
print("funded pairs searched:", n_f, "| both-swap fails:", fails_both, "| rhs-swap fails:", fails_rhs, "| lhs-swap fails:", fails_lhs)
# unfunded pairs violating the pinch (non-tautology witness)
viol = 0
for s in range(1, 300):
    for k in range(1, 300):
        if not phi_ge(k, s) and not (k ** 24 * (k + 1) ** 15 >= s ** 24 * (1 << (15 * v(s)))):
            viol += 1
print("unfunded pairs (s,k < 300) violating the pinch:", viol)
