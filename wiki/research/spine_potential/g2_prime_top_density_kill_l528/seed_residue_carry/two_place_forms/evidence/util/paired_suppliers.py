"""Finite fixed-source paired-block form and inverse-price tests."""
from fractions import Fraction as F
from math import gcd, log2
from . import weighted_kernel
from .checks import need
from .hankel import history, prefix, v2


def inverse(z, original_p, depth, cap=50000, multiplier=3, offset=1):
    """DFS with an exact optimistic price bound; cap does not mean exhaustion."""
    stack = [(z, 0, 0, ())]
    count = 0
    best = F(1)
    best_word = ()
    while stack and count < cap:
        x, ell, twos, word = stack.pop()
        count += 1
        gain = F(multiplier**ell, 1 << twos)
        if gain > best:
            best, best_word = gain, word
        if ell and gain > original_p:
            y = x
            for aa in word:
                need(v2(multiplier*y+offset) == aa, "inverse exact valuations")
                y = (multiplier*y+offset) >> aa
            need(y == z, "inverse actual endpoint")
            return dict(status="paid", nodes=count, source=str(x), word=word,
                        gain=str(gain), price=str(original_p), depth=depth,
                        cap=cap, max_exponent=8)
        if ell == depth or gain*F(multiplier, 2)**(depth-ell) <= original_p:
            continue
        for aa in range(8, 0, -1):
            m, rem = divmod((x << aa)-offset, multiplier)
            if rem == 0 and m > 0 and m & 1:
                stack.append((m, ell+1, twos+aa, (aa,)+word))
    return dict(status="exhausted_declared_domain" if not stack else "node_cap",
                nodes=count, depth=depth, cap=cap, max_exponent=8,
                best_gain=str(best), best_word=best_word, price=str(original_p))


def forms_at(n, tape, states, rows, anchor, r, multiplier=3, offset=1):
    t = 7*anchor
    count=2*r+48
    blocks=[tape[i:i+7] for i in range(t,len(tape)-6,7)]
    need(len(blocks)>=count,"complete fixed history supplies requested blocks")
    result=weighted_kernel.check(states[t],blocks[:count],r,multiplier,offset)
    A0, B0 = rows[t]
    bank = []
    for form in result["forms"]:
        if form["zero_pair"]:
            continue
        a, b = int(form["A"]), int(form["B"])
        aa, bb = a*A0, a*B0+(b << t)
        g = gcd(aa, bb)
        aa, bb = aa//g, bb//g
        precision = form["precision"]+t-v2(g)
        value = aa*n+bb
        h = abs(aa)+abs(bb)
        need(precision < 0 or value % (1 << precision) == 0,
             "pulled-back primitive form has full original precision")
        if value:
            need((1 << v2(value)) <= abs(n)*h,
                 "same-source nonzero height inequality")
        bank.append(dict(A=str(aa), B=str(bb), M=precision,
                         height=str(h), value_zero=not value,
                         actual_v2=v2(value),
                         guaranteed_surplus=precision-log2(h)))
    nz = [f for f in bank if not f["value_zero"]]
    return dict(anchor=anchor, r=r, degree=result["p"],
                dimension=result["dimension"], zero_pairs=len(result["forms"])-len(bank),
                source_zeros=sum(f["value_zero"] for f in bank),
                best=max(nz, key=lambda f:f["guaranteed_surplus"]) if nz else None,
                forms=bank, quotient_checked=result["actual_carry_quotient_checked"])


def paired_case(k, m):
    n = 36*m+31
    states, tape, cycle = history(n)
    need(cycle is not None, "complete retained realizer reaches its cycle")
    # Supply ample known cycle continuation without changing the source.
    while len(tape) < 1200:
        x=states[-1]
        tape.append(x & 1)
        states.append((3*x+1)//2 if x & 1 else x//2)
    rows = prefix(tape)
    digits = []
    macro = m
    for j in range(k):
        word = ''.join(map(str,tape[7*j:7*j+7]))
        need(word in ("1110110", "1101110"), "literal paired macro replay")
        epsilon = int(word == "1101110")
        digits.append(epsilon)
        nxt, rem = divmod(243*macro+106+epsilon,128)
        need(rem == 0 and states[7*(j+1)] == 36*nxt+31,
             "normalized and literal histories agree")
        need(macro % 128 == (87 if epsilon else 18), "exact residue selector")
        macro = nxt
    need(macro % 128 not in (18,87), "retained least realizer exits at next macro")
    forms = []
    for anchor in (0,1,k//2):
        for r in (8,12,18,24,36):
            if anchor+r <= k:
                forms.append(forms_at(n,tape,states,rows,anchor,r))
    inv = []
    for anchor in sorted({0,1,2,4,k//2,k}):
        price = F(243,128)**anchor
        # A full-prefix repair: 32m+27 --(1,2)--> 36m+31,
        # followed by the actual prefix. The short search cannot even
        # contain this witness once its depth falls below 5*anchor+2.
        paid_source = 32*m+27
        x = paid_source
        inherited = [1,2]
        for aa in inherited:
            need(v2(3*x+1) == aa, "canonical predecessor valuation")
            x = (3*x+1) >> aa
        need(x == n, "canonical predecessor reaches unchanged source")
        target_time = 7*anchor
        odd_times=[t for t in range(target_time+1) if states[t]&1]
        inherited.extend(b-a for a,b in zip(odd_times,odd_times[1:]))
        for aa in inherited[2:]:
            need(v2(3*x+1) == aa, "inherited original prefix valuation")
            x = (3*x+1) >> aa
        need(x == states[target_time], "full-prefix paid witness endpoint")
        need(F(3**len(inherited),1<<sum(inherited)) == F(9,8)*price,
             "full original price paid by inherited witness")
        inv.append(dict(anchor=anchor, x=str(states[7*anchor]),
                        fixed=inverse(states[7*anchor],price,12),
                        repaired=inverse(states[7*anchor],price,2*anchor+8),
                        inherited=dict(source=str(paid_source),word=inherited,
                                       relative_gain="9/8")))
    return dict(k=k, m=str(m), source=str(n), digits=digits,
                source_bits=log2(n), cycle=cycle, forms=forms, inverse=inv)


def control(multiplier, offset, n):
    states,tape,cycle=history(n,multiplier,offset,limit=1200)
    while len(tape)<1200:
        x=states[-1]
        tape.append(x&1)
        states.append((multiplier*x+offset)//2 if x&1 else x//2)
    rows=prefix(tape,multiplier,offset)
    return dict(multiplier=multiplier,offset=offset,n=n,cycle=cycle,
                forms=[forms_at(n,tape,states,rows,0,r,multiplier,offset)
                       for r in (8,12)])



def run():
    cases=[(12,2920730981538732438103),
           (24,20127668544328291988181674056598127396565591),
           (36,174224152747756474283323988432649966342519024263431618650347791831)]
    result=dict(cases=[paired_case(k,m) for k,m in cases],
                controls=[control(3,-1,5),control(3,-1,17),control(5,1,7)])
    for case,expected in zip(result["cases"],(8,34,53)):
        forms=[f for bank in case["forms"] for f in bank["forms"]]
        need(len(forms)==expected,"declared primitive form coverage")
        need(all(not f["value_zero"] for f in forms),"finite supplied forms are nonzero")
        need(len(case["inverse"])==6,"six inherited paid witnesses per source")
        need(all(row[kind]["status"]!="node_cap"
                 for row in case["inverse"] for kind in ("fixed","repaired")),
             "every bounded inverse search completes its declared domain or finds a witness")
    return result
