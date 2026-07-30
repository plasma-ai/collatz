#!/usr/bin/env python3
"""Evidence for the cocycle-subsumption section: the depth-1 mantissa
cocycle (a) on plus orbits, the twin's opposite sign on genuine twin
orbits, the exact telescoping identity (c), and the 1/(2 P) floor --
exact Fractions throughout -- plus two negative controls that must
fire (the sign-flipped plus cocycle and the plus-signed twin form must
both violate on the samples).

Exit 0 iff every identity holds on every collected pair AND both
negative controls fire.
"""
import sys
from fractions import Fraction

FAIL = 0
def check(ok, msg):
    global FAIL
    if not ok:
        FAIL += 1
    print(("PASS " if ok else "FAIL ") + msg)

def block(m):
    return "10" + "110" * m

P = block(3) + block(4)
Q = block(4) + block(3)

def member(code):
    return "".join(P if ch == "P" else Q for ch in code)

def least_representative(word):
    """Least positive residue mod 2^N whose T-orbit follows the word."""
    residue, mod = 0, 1
    for level in range(1, len(word) + 1):
        found = None
        for cand in (residue, residue + mod):
            rep = cand if cand > 0 else cand + (mod << 1)
            ok = True
            for ch in word[:level]:
                if rep % 2 != (1 if ch == "1" else 0):
                    ok = False
                    break
                rep = (3 * rep + 1) // 2 if rep % 2 else rep // 2
            if ok:
                found = cand
                break
        if found is None:
            return None
        residue = found
        mod <<= 1
    return residue if residue > 0 else residue + mod

def window_shape(seg):
    """Between consecutive depth-1 cells the segment is the cell's own
    '1', then g >= 1 zeros, then the FIRST s-1 ones of the next run
    (whose last one is the next cell): seg = '1' + '0'*g + '1'*(s-1).
    Return (g, s), else None."""
    if not seg or seg[0] != "1":
        return None
    g = 0
    i = 1
    while i < len(seg) and seg[i] == "0":
        g += 1
        i += 1
    t = len(seg) - i
    if g < 1 or seg != "1" + "0" * g + "1" * t:
        return None
    return g, t + 1

# ---- plus side: the {P,Q} witness sub-family ---------------------------------
CODES = ["PQ", "QP", "PPQ", "QQP", "PQQP", "QPPQ", "PQPQP", "QPQPQ"]

pairs = 0
chains = 0
cocycle_ok = True
identity_c_ok = True
floor_ok = True
flip_control_fires = 0
for code in CODES:
    w = member(code)
    n = least_representative(w)
    if n is None:
        check(False, f"cylinder realizer exists for code {code}")
        continue
    x = n
    Pprod = Fraction(1)
    ledger = [(x, Pprod)]
    for ch in w:
        if x % 2:
            Pprod *= 1 + Fraction(1, 3 * x)
            x = (3 * x + 1) // 2
        else:
            x //= 2
        ledger.append((x, Pprod))
    cells = []
    for k in range(len(w)):
        xk = ledger[k][0]
        y = xk + 1
        d = 0
        while y % 2 == 0:
            y //= 2
            d += 1
        if d == 1:
            cells.append((k, y, ledger[k][1]))
    for (k0, m0, P0), (k1, m1, P1) in zip(cells, cells[1:]):
        shape = window_shape(w[k0:k1])
        if shape is None:
            continue
        g, s = shape
        pairs += 1
        if 2 ** (g + s) * m1 != 3**s * m0 + 3 ** (s - 1) * (2**g - 1):
            cocycle_ok = False
        if 2 ** (g + s) * m1 == 3**s * m0 - 3 ** (s - 1) * (2**g - 1):
            pass  # flipped form agreed -- control did not fire on this pair
        else:
            flip_control_fires += 1
    if len(cells) >= 2:
        (k0, m0, P0), (kq, mq, Pq) = cells[0], cells[-1]
        Pseg = Pq / P0
        prod = Fraction(1)
        chain_ok = True
        for (ka, ma, Pa), (kb, mb, Pb) in zip(cells, cells[1:]):
            shape = window_shape(w[ka:kb])
            if shape is None:
                chain_ok = False
                break
            g, s = shape
            b = Fraction(3 ** (s - 1) * (2**g - 1), 2 ** (g + s))
            prod *= 1 - b / mb
        if chain_ok:
            chains += 1
            rhs = Fraction(m0 * (2 * mq - 1), mq * (2 * m0 - 1)) / Pseg
            if prod != rhs:
                identity_c_ok = False
            if not (prod >= Fraction(1, 2) / Pseg):
                floor_ok = False

check(pairs >= 30, f"plus side: {pairs} consecutive depth-1 pairs over {len(CODES)} members")
check(cocycle_ok, "cocycle (a): 2^(g+s) m' = 3^s m + 3^(s-1)(2^g - 1) exactly on every pair")
check(chains == len(CODES), f"identity (c) chains complete on all members ({chains}/{len(CODES)}, no vacuity)")
check(identity_c_ok, "identity (c): prod(1 - b/m') = m0(2mq-1) / (mq(2m0-1) P_seg), exact")
check(floor_ok, "floor: prod(1 - b/m') >= 1/(2 P_seg) on every member chain")
check(flip_control_fires > 0, f"negative control: sign-flipped plus cocycle violates ({flip_control_fires} pairs)")

# ---- twin side: genuine T_- orbits, depth v2(x - 1) ---------------------------
twin_pairs = 0
twin_ok = True
twin_control_fires = 0
for x0 in range(3, 4002, 2):
    x = x0
    word = []
    vals = [x]
    for _ in range(120):
        if x % 2:
            word.append("1")
            x = (3 * x - 1) // 2
        else:
            word.append("0")
            x //= 2
        vals.append(x)
        if x == 1:
            break
    w = "".join(word)
    cells = []
    for k in range(len(w)):
        xk = vals[k]
        if xk <= 1:
            break
        y = xk - 1
        d = 0
        while y > 0 and y % 2 == 0:
            y //= 2
            d += 1
        if d == 1:
            cells.append((k, y))
    for (k0, m0), (k1, m1) in zip(cells, cells[1:]):
        shape = window_shape(w[k0:k1])
        if shape is None:
            continue
        g, s = shape
        twin_pairs += 1
        if 2 ** (g + s) * m1 != 3**s * m0 - 3 ** (s - 1) * (2**g - 1):
            twin_ok = False
        if 2 ** (g + s) * m1 != 3**s * m0 + 3 ** (s - 1) * (2**g - 1):
            twin_control_fires += 1

check(twin_pairs > 100, f"twin side: {twin_pairs} consecutive depth-1 pairs on genuine T_- orbits")
check(twin_ok, "twin cocycle: 2^(g+s) m' = 3^s m - 3^(s-1)(2^g - 1) exactly (opposite sign)")
check(twin_control_fires > 0, f"negative control: plus-signed twin form violates ({twin_control_fires} pairs)")

print()
if FAIL == 0:
    print("COCYCLE_COLLAPSE_PASS")
    sys.exit(0)
print(f"COCYCLE_COLLAPSE_FAIL failures={FAIL}")
sys.exit(1)
