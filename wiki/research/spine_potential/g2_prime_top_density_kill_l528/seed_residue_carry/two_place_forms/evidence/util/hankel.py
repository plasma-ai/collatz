"""Exact finite Hankel and bounded inverse diagnostics on declared histories."""
from __future__ import annotations

from fractions import Fraction as F
from math import gcd, lcm, log2

from .checks import need
from .words import stage


def v2(n):
    n = abs(n)
    return (n & -n).bit_length() - 1 if n else None


def det(matrix):
    a = [list(row) for row in matrix]
    out = F(1)
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return F(0)
        if pivot != j:
            a[j], a[pivot] = a[pivot], a[j]
            out = -out
        d = a[j][j]
        out *= d
        for i in range(j + 1, len(a)):
            q = a[i][j] / d
            for k in range(j + 1, len(a)):
                a[i][k] -= q * a[j][k]
    return out


def prefix(tape, p=3, b=1):
    A, B = 1, 0
    rows = [(A, B)]
    for t, e in enumerate(tape):
        if e:
            A *= p
            B = p * B + b * (1 << t)
        rows.append((A, B))
    return rows


def local_form(times, k, size, stride, p=3, b=1):
    last = 2 * (size - 1) * stride
    if k + last >= len(times):
        return None
    sums = [F(0)]
    for i in range(last):
        sums.append(sums[-1] + F(b * (1 << (times[k+i] - times[k])), p**(i+1)))
    def value(x):
        return det([[F(x) + sums[(i+j)*stride] for j in range(size)] for i in range(size)])
    B = value(0)
    A = value(1) - B
    need(value(2) == 2*A+B, "Hankel determinant is affine in the source")
    if size == 2 and stride == 1:
        a = times[k+1] - times[k]
        need((A, B) == (F(b*((1 << a)-p), p*p), F(-b*b, p*p)), "exact adjacent determinant")
    den = lcm(A.denominator, B.denominator)
    A, B = int(A*den), int(B*den)
    g = gcd(A, B)
    if not g:
        return (0, 0)
    return (A//g, B//g)


def form_record(form, t, row, seed):
    A, B = form
    if A == B == 0:
        return {"identically_zero": True}
    ap, bp = row
    A, B = A*ap, A*bp+B*(1 << t)
    g = gcd(A, B)
    A, B = A//g, B//g
    H = abs(A)+abs(B)
    val = A*seed+B
    M = v2(val)
    need(val == 0 or (1 << M) <= max(1, abs(seed))*H,
         "exact nonzero integer height cap for this supplied finite seed")
    return {"zero_at_seed": val == 0, "M": M,
            "log2_height": log2(H), "surplus": None if M is None else M-log2(H),
            "constant_form": A == 0}


def bank(tape, anchors, seed, p=3, b=1, ordinary=False):
    rows = prefix(tape, p, b)
    times = [t for t, e in enumerate(tape) if e]
    clock = {t: i for i, t in enumerate(times)}
    out = []
    for label, t in anchors:
        if t not in clock:
            continue
        data = []
        for size in (2, 3, 4):
            for stride in (1, 2, 3, 4, 8, 16, 32, 64):
                if size == 4 and stride > 8:
                    continue
                form = local_form(times, clock[t], size, stride, p, b)
                if form is None:
                    continue
                rec = form_record(form, t, rows[t], seed)
                if rec.get("M") is not None:
                    # form_record already checks the integer height cap
                    # exactly; floating surplus is only a display label.
                    if not ordinary:
                        need(rec["M"] < len(tape), "formal seed precision is resolved")
                data.append(dict(size=size, stride=stride, **rec))
        nonzero = [r for r in data if r.get("surplus") is not None]
        best = max(nonzero, key=lambda r: r["surplus"]) if nonzero else None
        adjacent = next((r for r in data if r["size"] == 2 and r["stride"] == 1), None)
        out.append(dict(anchor=label, t=t, best=best, adjacent=adjacent,
                        zero_polynomials=sum(r.get("identically_zero", False) for r in data),
                        seed_zeros=sum(r.get("zero_at_seed", False) for r in data), forms=data))
    return out


def formal_tests():
    out = []
    for family in ("L4901_k1", "L4901_k2", "L4902"):
        tape, anchors = [], []
        for j in range(72):
            word = stage(j, family)
            if j in (0, 1, 2, 4, 8, 16, 32, 64):
                D = j+8 if family.startswith("L4901") else 8+int(j**.5)
                head = (D+1)*(1 if family.endswith("k1") else 2) if family.startswith("L4901") else 4*D+10
                anchors.extend([(f"{j}:deep", len(tape)), (f"{j}:shallow", len(tape)+head)])
            tape.extend(word)
        A, B = prefix(tape)[-1]
        modulus = 1 << len(tape)
        seed = (-B*pow(A, -1, modulus)) % modulus
        result = bank(tape, anchors, seed)
        out.append(dict(family=family, length=len(tape), anchors=result))
    return out


def history(n, p=3, b=1, limit=20000):
    states, tape, seen = [n], [], {}
    first_cycle = None
    for t in range(limit):
        x = states[-1]
        if x in seen:
            first_cycle = seen[x]
            break
        seen[x] = t
        e = x & 1
        tape.append(e)
        states.append((p*x+b)//2 if e else x//2)
    if first_cycle is None:
        return states, tape, None
    first_repeat = len(tape)
    for _ in range(800):
        x = states[-1]
        e = x & 1
        tape.append(e)
        states.append((p*x+b)//2 if e else x//2)
    return states, tape, (first_cycle, first_repeat)


def pd_indices(states, end):
    ds = [v2(x+1) for x in states]
    score = -10**100
    pd = []
    for t in range(len(states)-1, -1, -1):
        now = 3*ds[t]-2*t
        if now >= score and t < end and ds[t] <= 3:
            pd.append(t)
        score = max(score, now)
    return sorted(pd)


def inverse_ball(z, bound, original_A, original_t, p=3, b=1, depth=7, max_a=8):
    current = [(z, 0, ())]
    count, first_small, first_paid = 0, None, None
    for ell in range(1, depth+1):
        nxt = []
        for value, total, word in current:
            for a in range(1, max_a+1):
                m, rem = divmod((1 << a)*value-b, p)
                if rem or m <= 0 or m % 2 == 0:
                    continue
                count += 1
                new_word = (a,)+word
                new_total = total+a
                # Independently replay every reported witness.
                if m < bound:
                    cur = m
                    for aa in new_word:
                        need(v2(p*cur+b) == aa, "inverse witness exact valuation")
                        cur = (p*cur+b) >> aa
                    need(cur == z, "inverse witness endpoint")
                    row = dict(m=str(m), exponents=new_word, odd=ell, twos=new_total)
                    if first_small is None:
                        first_small = row
                    if p**ell * (1 << original_t) > original_A * (1 << new_total):
                        if first_paid is None:
                            first_paid = row
                nxt.append((m, new_total, new_word))
        current = nxt
    return dict(nodes=count, first_small=first_small, first_paid=first_paid,
                max_odd=depth, max_exponent=max_a)


def actual_tests():
    out = []
    sources = [1, 3, 27, (4**8-1)//3, 2**30, 7291,
               2**13*9-5, 2**25*9-5, 2**49*9-5]
    for n in sources:
        states, tape, cycle = history(n)
        need(cycle is not None, "complete positive calibration history reaches a cycle")
        end = cycle[1]
        pd = [t for t in pd_indices(states, end) if tape[t]]
        selected = sorted(set(pd[:3]+pd[len(pd)//2:len(pd)//2+2]+pd[-3:]))
        anchors = [(f"pd:{t}", t) for t in selected]
        forms = bank(tape, anchors, n, ordinary=True)
        rows = prefix(tape)
        inv = []
        for t in selected:
            bound = min(states[:t+1])
            inv.append(dict(t=t, x=str(states[t]), prefix_min=str(bound),
                            **inverse_ball(states[t], bound, rows[t][0], t)))
        out.append(dict(n=str(n), first_cycle=cycle, forms=forms, inverse=inv))
    controls = []
    for p,b,n,limit in ((3,-1,5,500), (3,-1,17,500), (5,1,7,1200)):
        states,tape,cycle = history(n,p,b,limit)
        anchors = [(str(t),t) for t in (0, 3, 10, 20, 50, 100) if t < len(tape) and tape[t]]
        controls.append(dict(p=p,b=b,n=n,cycle=cycle,
                             forms=bank(tape,anchors,n,p,b,ordinary=True)))
    return out, controls


def run():
    formal = formal_tests()
    actual, controls = actual_tests()
    return dict(formal=formal, actual=actual, controls=controls)
