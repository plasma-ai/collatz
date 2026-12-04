"""Exact-cylinder tests of CRT reading, without an integer orbit census.

The original and starred ordinary sets are generated at the five declared labels.
Covering measurements diagnose proposed real regularity; they do not prove
or refute an unspecified asymptotic regularity assertion.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from pathlib import Path
import json
import os
import math

HERE = Path(os.environ["P5_ZERO_FIBRE_OUTPUT"])


def need(ok, msg):
    if not ok:
        raise AssertionError(msg)


def val(z):
    return (z & -z).bit_length() - 1


def state(w):
    j = k = c = 0
    for d in w:
        c = 2 ** (d + 1) * c + 2**d * 3**k
        j += d + 1
        k += d
    return j, k, c


def kb(b):
    k = 0
    while 3**k <= 2 ** (b + 1):
        k += 1
    return k


def generate(b):
    x = 2**b
    future, past = {}, {}
    original_f = original_p = 0
    f_nodes = p_nodes = 0

    def fw(l, o, r, end, word):
        nonlocal original_f, f_nodes
        f_nodes += 1
        if l >= b + 1:
            if not x <= r < 2*x or end % 16 not in (4, 8, 12):
                return
            original_f += 1
            if 17*x <= 16*r <= 31*x:
                need(r not in future, "one ordinary future per complete cylinder")
                future[r] = (word, end)
            return
        for d in (2, 3):
            m = 2 ** (d + 1)
            t = ((2**d - end) * pow(3**o, -1, m)) % m
            rr = r + 2**l * t
            if rr >= 2*x:
                continue
            ee = (3**d * (end + 3**o*t) + 2**d) // m
            fw(l + d + 1, o + d, rr, ee, word + (d,))

    def bw(j, k, r, oldest, word, carry):
        nonlocal original_p, p_nodes
        p_nodes += 1
        if k >= kb(b):
            if not x <= r < 2*x or r % 16 not in (4, 8, 12) or oldest < 4:
                return
            if word[-1] == 2 and oldest % 3 == 0:
                return
            original_p += 1
            a, bb = word.count(2), word.count(3)
            low = state((2,)*a + (3,)*bb)[2]
            high = state((3,)*bb + (2,)*a)[2]
            need(low <= carry <= high, "complete-order carry extrema")
            corelo = -(-(2**j*x - low) // 3**k)
            corehi = -(-(2**j*2*x - high) // 3**k) - 1
            if corelo <= oldest <= corehi:
                need(r not in past, "canonical ordinary past ownership")
                past[r] = (word, oldest)
            else:
                need(not 17*x <= 16*r <= 31*x, "interior joint hits preserved")
            return
        for d in (2, 3):
            m = 3**d
            t = ((1 - 2*oldest) * pow(2**(j + 1), -1, m)) % m
            rr = r + 3**k*t
            if rr >= 2*x:
                continue
            yy = 2**d * ((2*(oldest + 2**j*t) - 1) // m)
            cc = 2**(d + 1)*carry + 2**d*3**k
            bw(j + d + 1, k + d, rr, yy, word + (d,), cc)

    fw(0, 0, 0, 0, ())
    bw(0, 0, 0, 0, (), 0)
    for z, (w, terminal) in future.items():
        zz = z
        for d in w:
            need(val(zz) == d, "literal forward guard")
            zz = (3**d*zz + 2**d) // 2**(d + 1)
        need(zz == terminal and val(zz) in (2, 3), "literal future terminal")
    for z, (w, oldest) in past.items():
        zz = z
        for d in w:
            need((2*zz - 1) % 3**d == 0, "literal inverse divisibility")
            zz = 2**d * ((2*zz - 1)//3**d)
            need(zz >= 4 and val(zz) == d, "literal inverse positivity and depth")
        need(zz == oldest, "literal oldest endpoint")
    return future, past, dict(f_nodes=f_nodes, p_nodes=p_nodes,
                             original_f=original_f, original_p=original_p)


def cover(values, modulus, base):
    rows = []
    for j in range(1, 14 if base == 2 else 9):
        boxes = {v*base**j//modulus for v in values}
        rows.append([j, len(boxes), base**j])
    consecutive_full = 0
    for j, count, total in rows:
        if count != total:
            break
        consecutive_full = j
    return dict(size=len(values), full_top_levels=consecutive_full, covers=rows)


def summarize(b, f, p, metadata):
    n, k = b + 5, kb(b) + 1
    aa, qq = 2**n, 3**k
    invq, inva = pow(qq, -1, aa), pow(aa, -1, qq)
    xf = {z: z*invq % aa for z in f}
    yp = {z: z*inva % qq for z in p}
    for z in set(f) | set(p):
        # Exact CRT reflection at the same literal integer, independent of
        # any putative distribution or word-tree regularity.
        need(((z*invq % aa)*qq + (z*inva % qq)*aa) % (aa*qq) == z,
             "CRT same-integer reflection")
    pieces = {}
    for name, data, phases, modulus, base in (("future", f, xf, aa, 2),
                                            ("past", p, yp, qq, 3)):
        pieces[name + "/all"] = cover(list(phases.values()), modulus, base)
        types = defaultdict(list)
        for z, (w, end) in data.items():
            types[(w.count(2), w.count(3))].append(z)
        if types:
            typ, zs = max(types.items(), key=lambda it: (len(it[1]), it[0]))
            pieces[name + "/largest_type"] = dict(type=typ,
                **cover([phases[z] for z in zs], modulus, base))
            for prefix in ((2, 3, 3), (3, 3), (2, 2)):
                chosen = [z for z in zs if data[z][0][:len(prefix)] == prefix]
                pieces[name + "/largest_type_prefix" + "".join(map(str, prefix))] = dict(
                    type=typ, prefix=prefix, **cover([phases[z] for z in chosen], modulus, base))
        native = (14, 5) if name == "future" else (8, 8)
        if native in types:
            pieces[name + "/native_type"] = dict(type=native,
                **cover([phases[z] for z in types[native]], modulus, base))
        for prefix in ((2, 3, 3), (3, 3), (2, 2)):
            chosen = [z for z in data if data[z][0][:len(prefix)] == prefix]
            pieces[name + "/prefix" + "".join(map(str, prefix))] = dict(prefix=prefix,
                **cover([phases[z] for z in chosen], modulus, base))
    zeros = len(set(f) & set(p))
    profiles = []
    ell = 0
    while True:
        modulus = 16*3**ell
        fc, pc = Counter(z % modulus for z in f), Counter(z % modulus for z in p)
        edges = sum(count*pc.get(residue, 0) for residue, count in fc.items())
        profiles.append([ell, edges, edges - zeros])
        if modulus >= 2**b:
            need(edges == zeros, "real resolution retains only zero difference")
            break
        ell += 1
    gcd_mass = profiles[0][2] + sum((3**ell - 3**(ell-1))*off
                                  for ell, _, off in profiles[1:])
    if b <= 27:
        pairs_checked = 0
        for a in f:
            for z in p:
                numerator = (xf[a]*qq + yp[z]*aa) % (aa*qq)
                need((2**b <= numerator < 2**(b+1)) == (a == z),
                     "literal interval is the selected CRT arc")
                pairs_checked += 1
    else:
        pairs_checked = 0
    return dict(b=b, F=len(f), P=len(p), zeros=zeros, n=n, k=k,
                metadata=metadata, pieces=pieces, profiles=profiles,
                nonzero_gcd_mass=gcd_mass, crt_pairs_checked=pairs_checked)


def root_power(a, power, rhs):
    lo, hi = 1.0, 2.0
    for _ in range(80):
        mid = (lo + hi)/2
        if mid**power < rhs(mid):
            lo = mid
        else:
            hi = mid
    return (lo + hi)/2


def main():
    rows = []
    precision_fixture = None
    for b in (12, 18, 27, 40, 60):
        f, p, meta = generate(b)
        expected = {12:(2,0),18:(1,2),27:(19,6),40:(188,71),60:(9601,1550)}[b]
        need((len(f), len(p)) == expected, "independent complete starred sizes")
        row = summarize(b, f, p, meta)
        rows.append(row)
        if b == 27:
            a=205011708
            word,end=f[a]
            lifted=a+2**(b+5)
            z=lifted
            for d in word:
                need(val(z)==d, "same complete forward word under the underresolved lift")
                z=(3**d*z+2**d)//2**(d+1)
            need(val(end)==3 and val(z)==4, "b+5 digits do not determine the terminal guard")
            precision_fixture=dict(b=b,z=a,lift=lifted,word=word,
                                   terminal=end,lift_terminal=z,modulus=2**(b+5))
        print(json.dumps({key:row[key] for key in ("b", "F", "P", "zeros", "nonzero_gcd_mass")}), flush=True)
        if b == 60:
            a, z = 1496361244528650920, 2286524905468081880
            need(a in f and z in p and a != z and (a-z) % (16*3**9) == 0,
                 "native nonzero selected edge survives the same sets")
    theta = root_power(0, 4, lambda z: z + 1)
    phi = root_power(0, 3, lambda z: z + 1)
    exponents = {str(q):math.log2(theta) + math.log(phi, q) for q in (3,5)}
    need(exponents["5"] < exponents["3"] < 17/30, "quinary exponent does not separate")
    out = dict(bands=rows, exponent_approximations=exponents,precision_fixture=precision_fixture,
               standing="Exact finite cylinders and CRT identities; no uniform regularity or exclusion theorem.")
    (HERE/"crt_geometry_result.json").write_text(json.dumps(out, indent=2) + "\n")


if __name__ == "__main__":
    main()
