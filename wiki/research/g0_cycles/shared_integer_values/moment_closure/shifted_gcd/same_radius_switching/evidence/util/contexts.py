"""Exact full-context residue and changed-offset controls."""

from .checks import require
from fractions import Fraction as F
from itertools import product

K = 1551848006402113504948370330097145984603738386486617026684794267558205
N_SOURCE = 11839660693375499763094865902530833059878748532867040171455559530


def req(cond, label):
    require(cond, label)


def v2(n):
    n = abs(n)
    require(n > 0, 'contexts.py: n > 0')
    return (n & -n).bit_length() - 1


class System:
    """Psi(Z)=3^(v2(Z)-c)*odd(Z)+K' on slice v2 in {s0, s0+1}; letters 0/1."""

    def __init__(self, s0, c, const, base=None):
        self.s0, self.c, self.K = s0, c, const
        self.r0 = s0 - c
        self.base = self.r0 if base is None else base  # 3-adic base exponent

    def s(self, bit):
        return self.s0 + bit

    def r(self, bit):
        return self.s0 + bit - self.c

    def step(self, z, bit):
        s = self.s(bit)
        require(v2(z) == s, 'contexts.py: v2(z) == s')
        return 3 ** self.r(bit) * (z >> s) + self.K

    def future(self, bits):
        w = [self.s(b) for b in bits]
        r, e = 1 << w[-1], w[-1] + 1
        for s in reversed(w[:-1]):
            r = ((r - self.K) * pow(3, -(s - self.c), 1 << e) % (1 << e)) << s
            e += s
        return r, 1 << e

    def past(self, bits):
        m3 = 3 ** self.base
        r = self.K % m3
        for b in bits:
            s = self.s(b)
            m3 *= 3 ** (s - self.c)
            r = (self.K + 3 ** (s - self.c) * r * pow(2, -s, m3)) % m3
        return r, m3

    def context(self, window):
        j = len(window) // 2
        r2, m2 = self.future(window[j:])
        r3, m3 = self.past(window[:j])
        return r2 + m2 * ((r3 - r2) * pow(m2, -1, m3) % m3), m2 * m3

    def fixed(self, word):
        P, Q, S = 1, 1, 0
        for b in word:
            a, bb = 3 ** self.r(b), 2 ** self.s(b)
            S = a * S + bb * Q
            P *= a
            Q *= bb
        return P, Q, F(self.K * S, Q - P)

    def slope(self, bit):
        return F(3 ** self.r(bit), 2 ** self.s(bit))


def rot(word, k):
    k %= len(word)
    return word[k:] + word[:k]


def compatible(window, V):
    j = len(window) // 2
    L = len(V)
    return all(window[l + j] == V[l % L] for l in range(-j, j + 1))


def ref_data(sys_, window, V):
    """k_V, endpoint check, predicted next letter for one context/reference."""
    j = len(window) // 2
    rho, M = sys_.context(window)
    _, _, zeta = sys_.fixed(V)
    p, q = zeta.numerator, zeta.denominator
    k, rem = divmod(q * rho - p, M)
    return rho, M, p, q, k, rem


def predicted_letter(sys_, V, j, k, Y):
    """Return 'V', 'switch', or 'exit' predicted from v2(k) (and Y for the
    cancellation case), and the predicted exit valuation when 'exit'."""
    L = len(V)
    vb = V[(j + 1) % L]
    sigma = sys_.s(vb)
    if k == 0:
        return "V", sigma
    vk = v2(k)
    if vk >= sigma:
        return "V", sigma
    if vk < sigma - 1:
        val = 1 + vk
        if val == sys_.s(1 - vb):
            return "switch", val
        return "exit", val
    # vk == sigma-1: cancellation, valuation > sigma
    val = v2(Y)
    if val == sys_.s(1 - vb):
        return "switch", val
    return "exit", val


def T1(sys_, j, maxlen):
    rows = 0
    refs_total = 0
    exit_vals = {}
    for window in product((0, 1), repeat=2 * j + 1):
        rho, M = sys_.context(window)
        req(0 < rho < M, "rho range")
        if sys_.K == K:
            u, rm = divmod((rho >> 17) - N_SOURCE, 3 ** 82)
            req(rho % 2 ** 17 == 0 and rm == 0 and u > 0 and u % 243 == 2,
                "ordinary source u=2 mod 243")
        # follow prescribed letters
        z = rho
        for b in window[j:]:
            z = sys_.step(z, b)
        Y = z
        actual_val = v2(Y)
        exit_vals[actual_val] = exit_vals.get(actual_val, 0) + 1
        vks = set()
        Pf = 1
        for b in window[j:]:
            Pf *= 3 ** sys_.r(b)
        Ppi = 1
        for b in window[:j]:
            Ppi *= 3 ** sys_.r(b)
        for L in range(1, maxlen + 1):
            for V in product((0, 1), repeat=L):
                if not compatible(window, V):
                    continue
                rho2, M2, p, q, k, rem = ref_data(sys_, window, V)
                req(rem == 0, "k integral")
                refs_total += 1
                # endpoint formula
                _, _, zplus = sys_.fixed(rot(V, j + 1))
                req(zplus.denominator == q, "rotation denominators equal")
                pred = zplus + F(2 * 3 ** sys_.base * Pf * Ppi * k, q)
                req(pred == Y, "endpoint formula")
                kind, val = predicted_letter(sys_, V, j, k, Y)
                req(val == actual_val, "exit valuation prediction")
                if k != 0 and v2(k) < sys_.s0 - 1:
                    vks.add(v2(k))
        req(len(vks) <= 1, "v2(k_V) reference independent below s0-1")
        rows += 1
    return rows, refs_total, exit_vals


def star_check(sys_, window, x, V, Vnew):
    """Check the exact adjacent identity for edge window -> window[1:]+(x,).
    Returns (h', k', q') with all identities asserted."""
    j = len(window) // 2
    rho, M = sys_.context(window)
    nw = window[1:] + (x,)
    rho2, M2 = sys_.context(nw)
    z1 = sys_.step(rho, window[j])
    # z1 must follow future letters window[j+1:]+(x,)
    z = z1
    for b in nw[j:]:
        z = sys_.step(z, b)  # asserts valuations
    h, rem = divmod(z1 - rho2, M2)
    req(rem == 0 and h >= 0, "edge carry integral")
    _, _, zeta = sys_.fixed(V)
    p, q = zeta.numerator, zeta.denominator
    k, rem = divmod(q * rho - p, M)
    req(rem == 0, "old k integral")
    _, _, zn = sys_.fixed(Vnew)
    pn, qn = zn.numerator, zn.denominator
    kn, rem = divmod(qn * rho2 - pn, M2)
    req(rem == 0, "new k integral")
    _, _, z1ref = sys_.fixed(rot(V, 1))
    lhs = F(kn, qn) + h
    ratio = F(3 ** sys_.r(window[0]), 2 ** sys_.s(x))
    rhs = ratio * F(k, q) + (z1ref - zn) / M2
    req(lhs == rhs, "adjacent identity (star)")
    # carry formula
    req(h == (z1ref / M2 + ratio * F(k, q)).__floor__(), "carry floor formula")
    defect = (z1ref - zn) / M2
    if defect != 0:
        num, den = defect.numerator, defect.denominator
        dv2 = (v2(num) if num else 99) - v2(den)
        req(dv2 == -1 - x, "switch defect 2-adic valuation -1-x")
    return h, k, q, kn, qn, defect


def prescribe_constant(sys_proto, V, laps, kval):
    """Changed constant K' so that the periodic radius laps*|V|-1 context of V
    has k = kval relative to V (L10135 construction)."""
    P, Q, S = 1, 1, 0
    for b in V:
        a, bb = 3 ** sys_proto.r(b), 2 ** sys_proto.s(b)
        S = a * S + bb * Q
        P *= a
        Q *= bb
    D = Q - P
    from math import gcd
    require(gcd(D, S) == 1, 'contexts.py: gcd(D, S) == 1')
    M = 2 * (P * Q) ** laps // 3 ** V[0] if sys_proto.base == sys_proto.r0 else None
    # general modulus from context
    m = len(V)
    j = laps * m - 1
    window = tuple(V[i % m] for i in range(-j, j + 1))
    tmp = System(sys_proto.s0, sys_proto.c, 1, sys_proto.base)
    _, Mc = tmp.context(window)
    Kp = (-kval * Mc * pow(S, -1, D)) % D
    if Kp % 2 == 0:
        Kp += abs(D)
    return Kp, window


def main():
    actual = System(422, 156, K, 266)
    print("== T1 actual K ==")
    for j, maxlen in ((1, 5), (2, 7), (3, 7)):
        rows, refs, ev = T1(actual, j, maxlen)
        print(f"radius {j}: contexts {rows}, references checked {refs}, "
              f"exit valuations {dict(sorted(ev.items()))}")

    print("== T2 lift 0 -> 000 ==")
    r0, m0 = actual.context((0,))
    r1, m1 = actual.context((0, 0, 0))
    t, rem = divmod(r1 - r0, m0)
    _, _, z = actual.fixed((0,))
    p, q = z.numerator, z.denominator
    k0, rem0 = divmod(q * r0 - p, m0)
    k1, rem1 = divmod(q * r1 - p, m1)
    req(rem == rem0 == rem1 == 0, "lift integrality")
    req(t == ((m1 // m0) * k1 - k0) // q and ((m1 // m0) * k1 - k0) % q == 0,
        "lift formula t=((M1/M0)k1-k0)/q")
    print("lift bits", t.bit_length(), "k0 bits", k0.bit_length(),
          "k1 bits", k1.bit_length(), "q bits", q.bit_length(),
          "v2(k0)", v2(k0), "v2(k1)", v2(k1))
    req(t.bit_length() == 844, "844-bit lift")

    print("== T3 carries 0,1,2 (changed K, word AB, radius 1) ==")
    a, b = 3 ** 266, 2 ** 422
    P, Q = 3 * a * a, 2 * b * b
    D, S = Q - P, b * (3 * a + 2 * b)
    M = 2 * P * Q
    for expected, val in enumerate((422, D.bit_length() - 2, D.bit_length() - 1)):
        Kp = -(2 ** val) * M * pow(S, -1, D) % D
        if Kp % 2 == 0:
            Kp += D
        sysp = System(422, 156, Kp, 266)
        window = (1, 0, 1)  # radius 1 periodic context of V=(0,1)
        V = (0, 1)
        h, k, q, kn, qn, d = star_check(sysp, window, 0, V, rot(V, 1))
        req(h == expected, f"carry {expected}")
        print(f"  prescribed v2 {val}: carry {h}, k bits {k.bit_length()}, "
              f"v2(k) {v2(k)}, k' bits {kn.bit_length()}, defect {d}")

    print("== T4 changed-constant switch controls ==")
    # V = (1,0) at radius 1: window (0,1,0); V-letter after context is V[0]=1 (B);
    # switch to A iff v2(k)=421.
    for label, V, kval in (("BA wrap-letter B, switch to A", (1, 0), 2 ** 421),
                           ("BA, switch to A, larger k", (1, 0), 2 ** 421 * 3 ** 5),
                           ):
        proto = System(422, 156, 1, 266)
        Kp, window = prescribe_constant(proto, V, 1, kval)
        sysp = System(422, 156, Kp, 266)
        rho, Mc = sysp.context(window)
        _, _, z = sysp.fixed(V)
        k, rem = divmod(z.denominator * rho - z.numerator, Mc)
        req(rem == 0 and k == kval, "prescribed k realised")
        j = len(window) // 2
        zz = rho
        for bb in window[j:]:
            zz = sysp.step(zz, bb)
        x = v2(zz) - 422
        req(x in (0, 1), "edge exists in slice")
        nw = window[1:] + (x,)
        Vwrap_new = nw[j:] + nw[:j]  # wrap reference of new context
        h, k, q, kn, qn, d = star_check(sysp, window, x, V, Vwrap_new)
        print(f"  {label}: next letter {x} (V-letter {V[(j+1) % len(V)]}), "
              f"dropped {window[0]}, carry {h}, defect 2-adic val "
              f"{(v2(d.numerator) - v2(d.denominator)) if d else None}")
        # also old wrap reference of the old context
        Vwrap_old = window[j:] + window[:j]
        rho_, M_, p_, q_, k_, rem_ = ref_data(sysp, window, Vwrap_old)
        print(f"    wrap-ref of source: v2(k)={v2(k_) if k_ else None}, "
              f"wrap letter {window[0]}")
    # switch with the other orientation: V=(0,1)? window (1,0,1), V-letter V[0]=0 (A),
    # switch to B needs v2(k)=421 and exact valuation 423 after cancellation.
    proto = System(422, 156, 1, 266)
    found = None
    for u in range(1, 400, 2):
        Kp, window = prescribe_constant(proto, (0, 1), 1, 2 ** 421 * u)
        sysp = System(422, 156, Kp, 266)
        rho, Mc = sysp.context(window)
        zz = rho
        for bb in window[1:]:
            zz = sysp.step(zz, bb)
        if v2(zz) == 423:
            found = (u, Kp, window)
            break
    req(found is not None, "A->B switch control found")
    if found:
        u, Kp, window = found
        sysp = System(422, 156, Kp, 266)
        nw = window[1:] + (1,)
        h, k, q, kn, qn, d = star_check(sysp, window, 1, (0, 1), nw[1:] + nw[:1])
        print(f"  AB, switch A->B at u={u}: dropped {window[0]}, carry {h}, "
              f"defect val {(v2(d.numerator) - v2(d.denominator))}")

    print("== T4b switches relative to BOTH V and the wrap reference ==")
    # V=(1,1,0) at radius 2: window (1,0,1,1,0); V-letter V[0]=1, wrap letter 1.
    # switch to A iff v2(k)=421; dropped B, appended A: ratio 3^267/2^422 is between two and three,
    # so carries 0,1,2 are all possible.
    V = (1, 1, 0)
    proto = System(422, 156, 1, 266)
    Kp0, window = prescribe_constant(proto, V, 1, 2 ** 421)
    P_, Q_, _ = System(422, 156, 1, 266).fixed(V)
    D_ = Q_ - P_
    for target in (F(1, 5), F(3, 5), F(19, 20)):
        u = int(target * D_ / 2 ** 421) | 1
        Kp, window = prescribe_constant(proto, V, 1, 2 ** 421 * u)
        sysp = System(422, 156, Kp, 266)
        j = len(window) // 2
        rho, Mc = sysp.context(window)
        zz = rho
        for bb in window[j:]:
            zz = sysp.step(zz, bb)
        x = v2(zz) - 422
        req(x == 0, "switch to A realised")
        nw = window[1:] + (x,)
        h, k, q, kn, qn, d = star_check(sysp, window, x, V, nw[j:] + nw[:j])
        Vw = window[j:] + window[:j]
        _, _, _, _, kw, _ = ref_data(sysp, window, Vw)
        print(f"  target fraction {target}: dropped {window[0]} appended {x}; "
              f"wrap letter {window[0]} -> switch w.r.t. wrap; v2(k_wrap)="
              f"{v2(kw) if kw else None}; carry {h}")
        req(kw != 0 and v2(kw) == 421, "wrap-switch has v2(k_wrap)=421")
    # V=(0,0,1): window (0,1,0,0,1); V-letter 0 (A), wrap letter 0; switch to B needs
    # v2(k)=421 and cancellation to exactly 423; dropped A so carry is automatically 0.
    V = (0, 0, 1)
    got = None
    for u in range(1, 2000, 2):
        Kp, window = prescribe_constant(proto, V, 1, 2 ** 421 * u)
        sysp = System(422, 156, Kp, 266)
        j = len(window) // 2
        rho, Mc = sysp.context(window)
        zz = rho
        for bb in window[j:]:
            zz = sysp.step(zz, bb)
        if v2(zz) == 423:
            got = (u, sysp, window)
            break
    req(got is not None, "A->B wrap-switch control")
    if got:
        u, sysp, window = got
        j = len(window) // 2
        nw = window[1:] + (1,)
        h, k, q, kn, qn, d = star_check(sysp, window, 1, V, nw[j:] + nw[:j])
        print(f"  V=001 u={u}: dropped {window[0]} appended 1, carry {h} (forced 0)")
        req(h == 0, "dropped-A carry zero")

    print("== T5 toy slice s in {2,3}, c=1 (slopes 3/4, 9/8) ==")
    toy_cycles = []
    for Kp in range(1, 400, 2):
        toy = System(2, 1, Kp, 1)
        seen_global = set()
        for z0 in range(4, 20000, 4):
            if z0 in seen_global:
                continue
            path = []
            z = z0
            ok = True
            pos = {}
            while True:
                if v2(z) not in (2, 3):
                    ok = False
                    break
                if z in pos:
                    break
                pos[z] = len(path)
                path.append(z)
                z = toy.step(z, v2(z) - 2)
                if z > 10 ** 12:
                    ok = False
                    break
            seen_global.update(path)
            if ok:
                cyc = path[pos[z]:]
                mn = min(cyc)
                if all(mn != c[0] for c in toy_cycles if c[1] == Kp):
                    i0 = cyc.index(mn)
                    cyc = cyc[i0:] + cyc[:i0]
                    word = tuple(v2(y) - 2 for y in cyc)
                    if len(set(word)) == 2:
                        toy_cycles.append((mn, Kp, cyc, word))
        if len(toy_cycles) >= 4:
            break
    for mn, Kp, cyc, word in toy_cycles[:4]:
        toy = System(2, 1, Kp, 1)
        m = len(word)
        j = m - 1
        nswitch = 0
        okall = True
        for i in range(m):
            wi = rot(word, i)
            window = tuple(wi[l % m] for l in range(-j, j + 1))
            rho, M = toy.context(window)
            if rho != cyc[i]:
                okall = False
            _, _, z = toy.fixed(wi)
            req(z == cyc[i], "toy cycle rational point")
            # wrap reference
            Vw = window[j:] + window[:j]
            _, _, zw = toy.fixed(Vw)
            kw, rem = divmod(zw.denominator * rho - zw.numerator, M)
            req(rem == 0, "toy wrap k integral")
            appended = wi[(j + 1) % m]
            wrapletter = window[0]
            if appended != wrapletter:
                nswitch += 1
                req(kw != 0 and v2(kw) == toy.s0 - 1, "toy switch v2(k)=s0-1")
            else:
                req(kw == 0 or v2(kw) >= toy.s(wrapletter), "toy wrap-edge valuation")
        req(okall, "toy cycle all zero sources at radius m-1")
        print(f"  K'={Kp} cycle len {m} word {''.join(map(str, word))} min {mn}: "
              f"zero sources at radius m-1 {okall}; switch edges w.r.t. wrap refs {nswitch}")

    return 0
