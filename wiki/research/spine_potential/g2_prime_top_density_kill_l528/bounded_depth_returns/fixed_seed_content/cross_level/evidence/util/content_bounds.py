"""Exact finite checks of suffix injectivity, composite factors, recurrence and shadows.

Infinite probability statements are proved separately. Positive lifts certify
only their replayed finite prefixes; checks remain active under optimization.
"""

from util.checks import require

from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, log2


def data(w, base=3, sign=1):
    a, b, e, o = 1, 1, 0, 0
    for bit in w:
        if bit == "1":
            a *= base
            e *= base
            o += 1
        else:
            e += sign * b
        b *= 2
    return a, b, e, o


def power_content():
    rows = []
    for base, sign in [(3, 1), (3, -1), (5, 1)]:
        for m in [1, 2, 4, 8, 16, 32]:
            w = "110" * m + "1110" * m
            a, b, e, _ = data(w, base, sign)
            aa, bb, ee, _ = data(w * 2, base, sign)
            g, gg = gcd(a - b, e), gcd(aa - bb, ee)
            require(aa == a * a and bb == b * b, 'aa == a * a and bb == b * b')
            require(ee == (a + b) * e, 'ee == (a + b) * e')
            require(gg == (a + b) * g, 'gg == (a + b) * g')
            rows.append(dict(base=base, sign=sign, m=m,
                             content_bits=log2(gg), inherited_bits=log2(a + b),
                             original_content=g))
    a, b, e, _ = data("100100")
    require((a, b, e, gcd(a - b, e)) == (9, 64, 66, 11), '(a, b, e, gcd(a - b, e)) == (9, 64, 66, 11)')
    # The residual cofactor need only be odd: x=5, z=6 -> z'=9.
    z, zz, g, c, v = 6, 9, 1, 0, 0
    m = abs(zz - z) // (2**v * g * 3**c)
    require(m == 3, 'm == 3')
    return dict(repeated_cross_level=rows,
                contracting_content_counterexample=dict(word="100100", a=a, b=b, e=e, g=11),
                cofactor_counterexample=dict(z=z, next_z=zz, m=m))


def full_composite_forms():
    p = "1110110"
    at, bt, et, ot = data(p)
    Yt = Fraction(at+et,bt)
    rows = []
    for m in [1,2,4,8,16,32]:
        w = "110"*m+"1110"*m
        forms = []
        for return_word in [w,w+w]:
            a,b,e,o = data(return_word)
            A,B = (a-b)*at,(a-b)*et+bt*e
            G = gcd(A,B)
            forms.append((A//G,B//G))
        require(forms[0] == forms[1], 'forms[0] == forms[1]')
        tape = p+w+w+"000110"
        a,b,e,o = data(tape)
        seed = (-e*pow(a,-1,b))%b+b
        orbit = [seed]
        for bit in tape:
            z = orbit[-1]
            require((z%2 == 0) == (bit == "1"), "(z % 2 == 0) == (bit == '1')")
            orbit.append(3*z//2 if bit == "1" else (z+1)//2)
        t,s = len(p),len(p)+2*len(w)
        require(orbit[t]%2 == 0 and orbit[s]%2 == 1, 'orbit[t] % 2 == 0 and orbit[s] % 2 == 1')
        A,B = forms[1]
        value = A*seed+B
        require(value%2**s == 0 and (value//2**s)%2 == 1, 'value % 2 ** s == 0 and value // 2 ** s % 2 == 1')
        h = abs(A)+abs(B)
        score = s-log2(h)
        lower = (14-5*log2(3))*m-log2(float(Yt+4))
        aw, bw, ew, _ = data(w)
        gw = gcd(aw-bw, ew)
        require(h <= 2**t * aw * (Yt+4) / gw,
                'exact height inequality for the repeated composite')
        rows.append(dict(m=m,t=t,s=s,primitive_A=A,primitive_B=B,
                         same_primitive_form=True,exact_M=s,
                         surplus=score,lower_bound=lower,
                         finite_seed_bits=seed.bit_length()))
    return rows


def suffix_tests():
    rows = []
    # Fixed odd count makes E mod 2^k injective; E itself is < base^k.
    # For q > base^k, each fixed-count congruence has at most one suffix.
    for base, sign in [(3, 1), (3, -1), (5, 1)]:
        for k in range(1, 13):
            groups = defaultdict(set)
            mod_groups = defaultdict(set)
            count = 0
            for bits in product("01", repeat=k):
                w = "".join(bits)
                a, b, e, o = data(w, base, sign)
                require(abs(e) < base**k, 'abs(e) < base ** k')
                require(e not in groups[o], 'e not in groups[o]')
                require(e % b not in mod_groups[o], 'e % b not in mod_groups[o]')
                groups[o].add(e)
                mod_groups[o].add(e % b)
                count += 1
            rows.append(dict(base=base, sign=sign, length=k, checked=count))
    # Test the conditional suffix bound for a variety of actual fixed prefixes.
    # Multipliers and deposits are handled separately for each suffix count.
    conditional = []
    for k in range(1, 9):
        q = 3**k + 2  # odd, coprime to six; primality is unnecessary
        for p in ["", "110", "1011001", "1110001011"]:
            a0, b0, e0, _ = data(p)
            accepted = []
            by_count = defaultdict(int)
            for bits in product("01", repeat=k):
                w = "".join(bits)
                a, b, e, o = data(w)
                if (a * e0 + b0 * e) % q == 0:
                    accepted.append(w)
                    by_count[o] += 1
            require(max(by_count.values(), default=0) <= 1, 'max(by_count.values(), default=0) <= 1')
            require(len(accepted) <= k + 1, 'len(accepted) <= k + 1')
            conditional.append(dict(k=k, prefix=p, modulus=q,
                                    accepted=len(accepted)))
    small_modulus_groups = defaultdict(list)
    for bits in product("01", repeat=6):
        w = "".join(bits)
        _, _, e, o = data(w)
        small_modulus_groups[o,e%5].append(w)
    collision = max(small_modulus_groups.values(), key=len)
    require(len(collision) > 1, 'len(collision) > 1')
    return dict(injective_suffixes=rows, conditional_congruences=conditional,
                small_modulus_negative_control=collision)


def exact_content_distribution():
    # Exhaustive small-word statistics are diagnostics, not the exponential
    # tail proof, whose constants are deliberately not estimated numerically.
    rows = []
    for n in [6, 8, 10, 12, 14, 16]:
        largest = 0
        weighted = Fraction(0)
        for bits in product("01", repeat=n):
            w = "".join(bits)
            a, b, e, o = data(w)
            if not o:
                continue
            g = gcd(a - b, e)
            largest = max(largest, g)
            if g**4 >= 2**n:
                weighted += Fraction(7**o * 3**(n-o), 10**n)
        rows.append(dict(length=n, largest_g=largest,
                         probability_log2g_ge_n_over4=str(weighted)))
    return rows


def subgroup_size(q):
    seen = {1}
    pending = [1]
    inv2 = pow(2, -1, q)
    gens = [inv2, 3 * inv2 % q]
    while pending:
        a = pending.pop()
        for g in gens:
            v = a * g % q
            if v not in seen:
                seen.add(v)
                pending.append(v)
    return len(seen)


def collision_tests():
    # Deterministic finite de Bruijn cycle, used only as a first-test tape.
    def debruijn(n):
        a = [0] * (2*n)
        out = []
        def rec(t, p):
            if t > n:
                if n % p == 0:
                    out.extend(a[1:p+1])
                return
            a[t] = a[t-p]
            rec(t+1, p)
            for j in range(a[t-p]+1, 2):
                a[t] = j
                rec(t+1, t)
        rec(1, 1)
        return out
    symbols = debruijn(8) * 3
    tape = "".join("1110" if b else "110" for b in symbols)
    cuts = [0]
    for b in symbols:
        cuts.append(cuts[-1] + (4 if b else 3))
    pref = [data("")]
    a, b, e, o = pref[0]
    for bit in tape:
        if bit == "1":
            a *= 3
            e *= 3
            o += 1
        else:
            e += b
        b *= 2
        pref.append((a, b, e, o))
    seed = (-e * pow(a, -1, b)) % b + b
    orbit = [seed]
    for bit in tape:
        z = orbit[-1]
        require((z % 2 == 0) == (bit == "1"), "(z % 2 == 0) == (bit == '1')")
        orbit.append(3*z//2 if bit == "1" else (z+1)//2)
    rows = []
    for q in [5, 7, 11, 13, 25, 35]:
        hq = subgroup_size(q)
        for r, j in [(0, 0), (1, 0), (1, 2), (2, 4)]:
            seen = {}
            found = None
            for s in cuts[:-4]:
                aa, bb, ee, oo = pref[s]
                if oo < r:
                    continue
                state = (aa * pow(bb, -1, q) % q,
                         ee * pow(bb, -1, q) % q,
                         ee * pow(bb, -1, 3**r) % (3**r),
                         tape[s:s+j])
                if state not in seen:
                    seen[state] = s
                    continue
                t = seen[state]
                av, bv, ev, ow = data(tape[t:s])
                gw = gcd(av-bv, ev)
                at, bt, et, ot = pref[t]
                A, B = (av-bv)*at, (av-bv)*et + bt*ev
                G = gcd(A, B)
                v = 0
                while s+v < len(tape) and tape[t+v] == tape[s+v]:
                    v += 1
                if s+v == len(tape):
                    continue
                require(gw % q == 0, 'gw % q == 0')
                require(G % (q*3**r) == 0, 'G % (q * 3 ** r) == 0')
                require(v >= j, 'v >= j')
                delta = orbit[s]-orbit[t]
                require(delta > 0 and delta % (2**v*G) == 0, 'delta > 0 and delta % (2 ** v * G) == 0')
                require((delta // 2**v) % 2 == 1, 'delta // 2 ** v % 2 == 1')
                modulus = q*3**r*2**j
                require(orbit[t] % modulus == orbit[s] % modulus, 'orbit[t] % modulus == orbit[s] % modulus')
                require(A*seed+B == 2**s*delta, 'A * seed + B == 2 ** s * delta')
                height = (abs(A)+abs(B))//G
                require(2**(s+v) <= seed*height, '2 ** (s + v) <= seed * height')
                found = dict(q=q, r=r, forward_j=j, t=t, s=s,
                             states=len(seen), group_bound=q*hq*3**r*2**j,
                             v=v, g=gw, full_g=G,
                             single_finite_seed_bits=seed.bit_length(),
                             surplus=s+v-log2(height))
                break
            rows.append(found or dict(q=q,r=r,forward_j=j,no_collision_in_test=True))
    return rows


def shadow_tests():
    # A finite positive lift of one macro word, with a prescribed formal
    # periodic tail used only to evaluate the real shadow exactly.
    # Integral replay is claimed only on the finite prefix.
    symbols = [int(c) for c in "0000100110101111"] * 8
    word = "".join("1110" if s else "110" for s in symbols)
    a, b, e, _ = data(word+"110")
    seed = (-e*pow(a, -1, b)) % b + b
    actual = [seed]
    multipliers = [Fraction(1)]
    for symbol in symbols:
        block = "1110" if symbol else "110"
        aa, bb, ee, _ = data(block)
        z = actual[-1]
        require(z % 4 == 0, 'z % 4 == 0')
        for bit in block:
            require((z % 2 == 0) == (bit == "1"), "(z % 2 == 0) == (bit == '1')")
            z = 3*z//2 if bit == "1" else (z+1)//2
        actual.append(z)
        multipliers.append(multipliers[-1]*Fraction(aa,bb))
    shadows = [Fraction(4)]
    for symbol in reversed(symbols):
        lam = Fraction(27,16) if symbol else Fraction(9,8)
        shadows.append((Fraction(1,2)+shadows[-1])/lam)
    shadows.reverse()
    omega = seed+shadows[0]
    require(all(Fraction(8,11) <= x <= 4 for x in shadows), 'all((Fraction(8, 11) <= x <= 4 for x in shadows))')
    for i in range(len(symbols)):
        require(multipliers[i]*omega == actual[i]+shadows[i], 'multipliers[i] * omega == actual[i] + shadows[i]')
        theta = multipliers[i]*omega/4
        frac = theta-theta.numerator//theta.denominator
        # Finite periodic endpoint can give shadow exactly four.
        require(frac == (shadows[i]/4) % 1, 'frac == shadows[i] / 4 % 1')
    rows = []
    for k in [2,4,8,16,24,32]:
        groups = defaultdict(list)
        for i in range(len(symbols)-k+1):
            groups[tuple(symbols[i:i+k])].append(shadows[i]/4)
        checked = 0
        maximum_ratio = Fraction(0)
        maximum_width = Fraction(0)
        for w, values in groups.items():
            if len(values) < 2:
                continue
            lam = Fraction(1)
            for s in w:
                lam *= Fraction(27,16) if s else Fraction(9,8)
            width = max(values)-min(values)
            bound = Fraction(9,11)/lam
            require(width <= bound, 'width <= bound')
            maximum_ratio = max(maximum_ratio, width/bound)
            maximum_width = max(maximum_width,width)
            checked += 1
        rows.append(dict(macro_word_length=k, groups_checked=checked,
                         max_width=float(maximum_width),
                         max_fraction_of_exact_bound=float(maximum_ratio)))
    return dict(seed_bits=seed.bit_length(),
                global_shadow_width=float((max(shadows)-min(shadows))/4),
                conditional=rows)
