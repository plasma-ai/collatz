"""Exact first tests of signed native coding and height composition.

Finite positive lifts are witnesses only for their retained finite words.
Nothing here claims an infinite positive survivor. All checks stay active -O.
"""
from fractions import Fraction as F
from itertools import product
from .common import need

P, Q = 243, 128
THETA = F(Q, P)
OUT = {}


def mt(s):
    r = s % 256
    need(r in (1, 255), "native sigma domain")
    d = 1 if r == 1 else -1
    return (P*s - 115*d)//Q


def code_lift(switches, state=1, cls=213):
    """Prescribe all m transitions of j and the final native sigma state.

    q^m*j_m = p^m*j_0 + C. Mod q^m this fixes j_0.
    The class 256*j_0+state=cls mod230 is one extra mod115 condition.
    """
    c = 0
    d = state
    ds = [d]
    for i, s in enumerate(switches):
        c = P*c + Q**i*d*s
        d *= 1-2*s
        ds.append(d)
    modulus = Q**len(switches)
    residue = (-c*pow(P**len(switches), -1, modulus)) % modulus
    t = ((cls-state-256*residue)//2 * pow(128*modulus, -1, 115)) % 115
    j = residue + modulus*t
    if j == 0:
        j += 115*modulus
    s0 = 256*j+state
    need(s0 % 230 == cls and s0 > 1, "positive original invariant class")
    js, sigmas = [j], [s0]
    for sw, d in zip(switches, ds):
        e = d*sw
        need((P*j+e) % Q == 0, "literal j transition is integral")
        j = (P*j+e)//Q
        js.append(j)
        sigmas.append(256*j+d*(1-2*sw))
        need(mt(sigmas[-2]) == sigmas[-1], "literal native sigma transition")
    v = (s0-213)//230
    x = 36*v+31
    start = x
    blocks = []
    for _ in range(len(switches)+1):
        bits = []
        for _ in range(7):
            bits.append(str(x % 2))
            x = (3*x+1)//2 if x % 2 else x//2
        block = "".join(bits)
        need(block in ("1101110", "1110110"), "literal positive original GE block")
        blocks.append(block)
    return dict(sigma0=s0, v0=v, x0=start, switch_word="".join(map(str, switches)),
                states=ds, js=js, sigmas=sigmas, native_blocks=blocks)


def folded_checks():
    # a is scaled by p: inverses are h0(a)=theta*a and h1(a)=1-theta*a.
    # Their images cover [0,1], with overlap [115/243,128/243].
    need(1-THETA < THETA, "overlapping inverse intervals")
    counts = []
    for m in range(1, 11):
        count = 0
        for switches in product((0, 1), repeat=m):
            a = F(1, 2)
            suffix = [a]
            for sw in reversed(switches):
                a = THETA*a if sw == 0 else 1-THETA*a
                need(0 < a < 1, "every inverse image is strictly interior")
                suffix.append(a)
            seq = list(reversed(suffix))
            for t, sw in enumerate(switches):
                nxt = seq[t]/THETA if sw == 0 else (1-seq[t])/THETA
                need(nxt == seq[t+1], "forward folded correspondence")
            count += 1
        need(count == 2**m, "full binary switch language")
        counts.append(count)
    OUT["folded_word_counts"] = counts
    OUT["folded_overlap_scaled"] = [str(1-THETA), str(THETA)]
    # All finite patterns have positive native lifts in the actual GE class.
    count = 0
    for m in range(1, 9):
        for bits in product((0, 1), repeat=m):
            for state in (-1, 1):
                code_lift(bits, state)
                count += 1
    OUT["positive_finite_code_lifts"] = count
    # 010 and 111 have the common interior u=1 and start at opposite states.
    w = [0, 1, 0, 1, 1, 1]
    lift = code_lift(w)
    need(lift["states"][0] == 1 and lift["states"][3] == -1,
         "opposite-state coexistence witness")
    OUT["opposite_window_witness"] = lift
    # A real infinite periodic continuation validates the exact shadow bounds,
    # but does not continue the positive integer lift indefinitely.
    a, b = F(1), F(0)
    for sw in reversed(w):
        a, b = (THETA*a, THETA*b) if sw == 0 else (-THETA*a, 1-THETA*b)
    fixed = b/(1-a)
    cur = fixed
    real = [cur]
    for sw in w:
        cur = cur/THETA if sw == 0 else (1-cur)/THETA
        need(0 < cur < 1, "periodic real orbit interior")
        real.append(cur)
    need(cur == fixed, "periodic real shadow closes")
    OUT["periodic_real_shadow_scaled"] = list(map(str, real))


def repeat_checks():
    # Alternation gives opposite affine carries for opposite starting states.
    # Test exact difference/sum divisibility on all repetitions in finite lifts.
    samples = ([0]*8+[1]+[0]*8, [0, 1, 0, 1, 0, 1, 0, 1],
               [1]*18, [0, 1, 1, 0, 1, 0, 0, 1]*3)
    counts = {"same": 0, "opposite": 0}
    examples = {}
    for w in samples:
        row = code_lift(w)
        js, ds = row["js"], row["states"]
        for m in range(1, len(w)):
            for i in range(len(w)-m+1):
                for k in range(i+1, len(w)-m+1):
                    if w[i:i+m] != w[k:k+m]:
                        continue
                    eps = ds[k]*ds[i]
                    h = js[k]-eps*js[i]
                    h2 = js[k+m]-eps*js[i+m]
                    need(h > 0 and h % Q**m == 0, "signed repetition divisibility")
                    need(Q**m*h2 == P**m*h, "signed repetition affine identity")
                    bound = 2*(F(js[0])+F(1, P-Q))*F(P, Q)**k
                    need(Q**m <= h < bound, "signed repetition height bound")
                    key = "same" if eps == 1 else "opposite"
                    counts[key] += 1
                    if key not in examples and m >= 3:
                        examples[key] = dict(i=i, k=k, m=m, j0=js[0],
                                             initial_sum_or_difference=h,
                                             quotient=h//Q**m)
    OUT["signed_repetition_checks"] = counts
    OUT["signed_repetition_examples"] = examples


def minimum_height_checks(depth=18):
    # Two exact lifts per residue: no scan of a 128**depth interval.
    rows = [(0, 0, "")]
    minima = [1]
    records = []
    ppower, qpower = 1, 1
    for d in range(1, depth+1):
        inv = pow(ppower, -1, Q)
        nxt = []
        for residue, endpoint, word in rows:
            for target, carry, label in ((18, 106, "B"), (87, 107, "A")):
                t = ((target-endpoint)*inv) % Q
                r = residue + qpower*t
                v = (P*(endpoint+ppower*t)+carry)//Q
                need((P*(endpoint+ppower*t)+carry) % Q == 0, "lift endpoint integer")
                nxt.append((r, v, word+label))
        rows = nxt
        ppower *= P
        qpower *= Q
        best = min(rows)
        minima.append(best[0])
        v = best[0]
        for c in best[2]:
            need(v % Q == (87 if c == "A" else 18), "minimum's exact native blocks")
            v = (P*v+Q-1)//Q
        need(v == best[1], "minimum exact endpoint")
        records.append(dict(depth=d, minimum=best[0], code=best[2], endpoint=v))
    failures = []
    for i in range(1, depth):
        for j in range(1, depth-i+1):
            if minima[i+j] < minima[i]*minima[j]:
                failures.append(dict(i=i, j=j, minimum_i=minima[i], minimum_j=minima[j],
                                     minimum_sum=minima[i+j]))
    OUT["minimum_positive_lifts"] = records
    OUT["supermultiplicative_counterexamples"] = failures[:12]
    OUT["one_step_ratio_minimum"] = str(min(F(minima[d+1], minima[d]) for d in range(1, depth)))


def source_inverse_height_checks():
    bound = F(287, 115)
    maximum = F(0)
    for code in product(("1101110", "1110110"), repeat=8):
        odds, carry = 0, 0
        for t, bit in enumerate(map(int, "".join(code))):
            if bit:
                odds += 1
                carry = 3*carry + (1 << t)
            value = F(carry, 3**odds)
            need(value < bound, "all GE prefix inverse heights below 287/115")
            maximum = max(maximum, value)
    need(maximum == bound*(1-F(128, 243)**8), "all-A exact extremal block inverse height")
    # A genuine positive numerical meeting checks the sign of the derived bound:
    # source 5 uses 100, donor 1 uses 101, equal clock3, more donor odd letters.
    source_a, source_b = F(3, 8), F(1, 8)
    donor_a, donor_b = F(9, 8), F(7, 8)
    need(source_a*5+source_b == donor_a*1+donor_b == 2, "positive numerical test root")
    need(F(5) <= F(3, 2)*4 + source_b/(2*source_a), "uniform bound orientation")
    OUT["GE_inverse_height_bound"] = str(bound)
    OUT["GE_inverse_height_eight_block_max"] = str(maximum)
    OUT["uniform_high_donor_odd_threshold_for_k64"] = str(F(3, 2)*64+bound/2)


def run():
    OUT.clear()
    folded_checks()
    repeat_checks()
    minimum_height_checks()
    source_inverse_height_checks()
    need(OUT["positive_finite_code_lifts"] == 1020,
         "all finite words of lengths one through eight and both signs")
    witness = OUT["opposite_window_witness"]
    need(witness["x0"] == 14257861169085607
         and witness["sigma0"] == 91091890802491393,
         "retained positive opposite-state witness")
    minima = {r["depth"]: r["minimum"] for r in OUT["minimum_positive_lifts"]}
    need((minima[1], minima[2], minima[4]) == (18, 2706, 6831634)
         and minima[4] < minima[2]**2, "exact scalar-height counterexample")
    need(minima[17] == 5010372820818277047519744114194
         and minima[18] == 22680782320835087856679906439767,
         "complete depth-eighteen residue construction")
    need(OUT["signed_repetition_checks"] == {"same": 851, "opposite": 864},
         "complete stated signed repetition panel")
    need(OUT["periodic_real_shadow_scaled"][0] == '746630711424/1752113787683',
         "real periodic shadow is retained separately from the finite positive lift")
    return OUT
