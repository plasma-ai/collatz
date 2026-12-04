"""Sharpened (2-adic class) energy certificate: exact core.

Maps x -> (q x + c)/2^e on odd x.  A cyclic word w (exponents) is cut at
positions cuts[0] < ... < cuts[m-1] (cyclic).  Block s runs from cuts[s] to
cuts[s+1].  Odd weights h_s.  Lookahead r blocks fixes the 2-adic class of
every weighted boundary difference d_s = h_{s+1} x_{s+1} - h_s x_s modulo
2^{M_s}, M_s = 1 + (exponent sum of blocks s+1..s+r).

Certificate (sharpened CI): there is t with, for every s,
    p_s - alpha_s n_plus_s / 2 < t < p_s + alpha_s |n_minus_s| / 2,
where n_plus (n_minus) is the least positive (greatest negative) member of
the allowed class c_s + 2^{M_s} Z, and all mu_s < 1.  Together with
(NZ): some class c_s != 0 or the p_s not all equal, it excludes integrality.
"""
from fractions import Fraction as F

def seg_map(seg, q=3, c=1):
    """Return (k, a, lam, beta) with f(x) = lam x + beta over the segment."""
    k = len(seg)
    a = sum(seg)
    b = 0
    S = 0
    for j, e in enumerate(seg):
        b += q ** (k - 1 - j) * 2 ** S
        S += e
    return (k, a, F(q ** k, 2 ** a), F(c * b, 2 ** a))

def cyl_class(seg, q=3, c=1):
    """Class of odd x mod 2^(a+1) whose exponent word begins with seg."""
    k = len(seg)
    a = sum(seg)
    b = 0
    S = 0
    for j, e in enumerate(seg):
        b += q ** (k - 1 - j) * 2 ** S
        S += e
    mod = 2 ** (a + 1)
    Dw = 2 ** a - q ** k
    return (c * b * pow(Dw % mod, -1, mod) % mod, a + 1)

def check_cyl(seg, q=3, c=1, tries=2000):
    """Brute-force check of cyl_class on small odd integers."""
    cls, M = cyl_class(seg, q, c)
    mod = 2 ** M
    for x in range(1, tries, 2):
        y = x
        ok = True
        for e in seg:
            t = q * y + c
            v = (t & -t).bit_length() - 1 if t != 0 else 99
            if v != e:
                ok = False
                break
            y = t >> e
        if ok != (x % mod == cls):
            return False
    return True

def blocks_of(word, cuts):
    K = len(word)
    m = len(cuts)
    out = []
    for s in range(m):
        a0 = cuts[s]
        a1 = cuts[(s + 1) % m]
        if m == 1:
            seg = word[a0:] + word[:a0]
        elif a1 > a0:
            seg = word[a0:a1]
        else:
            seg = word[a0:] + word[:a1]
        out.append(seg)
    return out

def rational_cycle(word, q=3, c=1):
    """Exact rational odd values x_i of the cyclic word (all rotations)."""
    K = len(word)
    vals = []
    for i in range(K):
        rot = word[i:] + word[:i]
        k, a, lam, beta = seg_map(rot, q, c)
        vals.append(beta / (1 - lam))
    return vals

def certificate(word, cuts, h, r=1, q=3, c=1, want_detail=False):
    """Evaluate standard and sharpened CI.  Returns dict."""
    m = len(cuts)
    segs = blocks_of(word, cuts)
    maps = [seg_map(sg, q, c) for sg in segs]
    mu, p, al = ([], [], [])
    for s in range(m):
        k, a, lam, beta = maps[s]
        hs, hn = (h[s], h[(s + 1) % m])
        mus = lam * hn / hs
        if mus >= 1:
            return {'contract': False}
        nus = beta * hn
        mu.append(mus)
        p.append(nus / (1 - mus))
        al.append((1 + mus) / (1 - mus))
    lo_std, hi_std = (max((p[s] - al[s] for s in range(m))), min((p[s] + al[s] for s in range(m))))
    lo_sh, hi_sh = (None, None)
    cls_list = []
    for s in range(m):
        wn = []
        for i in range(1, r + 1):
            wn += segs[(s + i) % m]
        ws = segs[s] + wn
        cn, Mn = cyl_class(wn, q, c)
        cs, Ms = cyl_class(ws, q, c)
        M = Mn
        mod = 2 ** M
        cl = (h[(s + 1) % m] * cn - h[s] * cs) % mod
        if cl == 0:
            npos, nneg = (mod, -mod)
        else:
            npos, nneg = (cl, cl - mod)
        cls_list.append((cl, M))
        l = p[s] - al[s] * npos / 2
        u = p[s] + al[s] * -nneg / 2
        lo_sh = l if lo_sh is None else max(lo_sh, l)
        hi_sh = u if hi_sh is None else min(hi_sh, u)
    nz_p = len(set(p)) > 1
    nz_c = any((cl != 0 for cl, M in cls_list))
    res = {'contract': True, 'std': lo_std < hi_std and nz_p, 'sharp': lo_sh < hi_sh and (nz_p or nz_c), 'std_gap': hi_std - lo_std, 'sharp_gap': hi_sh - lo_sh}
    if want_detail:
        res.update(p=p, al=al, mu=mu, cls=cls_list, segs=segs)
    return res

def actual_d(word, cuts, h, q=3, c=1):
    vals = rational_cycle(word, q, c)
    m = len(cuts)
    return [h[(s + 1) % m] * vals[cuts[(s + 1) % m]] - h[s] * vals[cuts[s]] for s in range(m)]
