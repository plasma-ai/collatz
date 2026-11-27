"""Whole-source replays, symbolic-ray repair, and bounded-clock controls."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
from .banks import word_bank, word_endpoint
from .dynamics import forward_block, need

HERE = Path(__file__).resolve().parents[1]


def new_cover_replays(fixtures):
    rows = []
    for fixture in fixtures:
        length = 4 if fixture["residue"] == 166074 else 3
        targets = {tuple(v["state"]): v for v in fixture["tails"]}
        for word in product((2, 3), repeat=length):
            original = word_endpoint(word)
            binary = 2**original["L"]
            modulus = fixture["modulus"]
            n = original["residue"] + binary*((fixture["residue"]-original["residue"])
                    *pow(binary, -1, modulus) % modulus)
            if n == 0:
                n += binary*modulus
            x = n
            for d in word:
                for bit in (1,)*d+(0,):
                    need(x % 2 == bit, "complete positive original prefix")
                    x = (3*x+1)//2 if bit else x//2
            bank = word_bank(word, 8)
            selected = next(z for z in targets if z in bank)
            tail = targets[selected]
            full = list(bank[selected])+list(tail["path"])
            y, E = x, 0
            for e in full:
                need((2**e*y-1) % 3 == 0, "actual full inverse integrality")
                y = (2**e*y-1)//3
                need(y > 0 and y % 2 == 1, "actual full inverse positivity")
                E += e
            oldprice = F(3**original["k"], binary)
            newprice = F(3**len(full), 2**E)
            need(newprice > oldprice, "full original multiplier improvement")
            rows.append({"source": n, "word": word, "endpoint": x, "ancestor": y,
                         "target": selected, "path": full,
                         "original_price": str(oldprice), "inverse_price": str(newprice)})
    need(len(rows) == 24, "all three/four-block source-cylinder replays")
    return rows


def rays_and_controls():
    for s in range(1, 65):
        z = s, 5*2**s-1
        need(forward_block(z, 2)[0] == (s+1, 5*2**(s+1)-1), "ray block 2")
        need(forward_block(z, 3) is None, "ray block 3")
    actual = []
    for k in range(1, 13):
        n, s = 8**k-5, 3
        x, y = n, 2**s*(n+5)-1
        for j in range(k):
            need((9*x+5) % 8 == 0, "ordinary two-block prefix")
            x = (9*x+5)//8
            for _ in range(2):
                need(y % 4 == 3, "actual companion exponent one")
                y = (3*y+1)//2
            need(y == 2**(s+j+1)*x+5*2**(s+j+1)-1, "actual ray coupling")
        need(x % 2 == 0, "positive original cannot continue this all-2 prefix")
        actual.append({"k": k, "n": n, "endpoint": x, "companion": y})
    controls = {}
    for multiplier, b in ((3, 1), (3, -1), (5, 1)):
        count = 0
        for n in range(1, 128, 2):
            nn = multiplier*n+b
            if nn <= 0:
                continue
            a = (nn & -nn).bit_length()-1
            xn = nn//2**a
            for s in range(6):
                for K in range(-16, 17):
                    m = 2**s*n+K
                    if m <= 0 or m % 2 == 0:
                        continue
                    mm = multiplier*m+b
                    if mm <= 0:
                        continue
                    e = (mm & -mm).bit_length()-1
                    if e > s+a:
                        continue
                    N = multiplier*K-b*(2**s-1)
                    val = (abs(N) & -abs(N)).bit_length()-1 if N else s+a+1
                    need(e == min(val, s+a), "unique exponent control")
                    sp, Kp = s+a-e, N//2**e
                    need(mm//2**e == 2**sp*xn+Kp, "controlled affine carry")
                    count += 1
        controls[str((multiplier, b))] = count
    return {"symbolic_ray_checks": 64, "positive_ray_replays": actual,
            "signed_and_quinary_one_step_checks": controls}


def bounded_clock_h2_countermodel():
    # Infinite construction: r_j=3*16^j, burst at b_j=2*r_j. Fill gaps by
    # 110. A has 1^r 0 1^r 00, B has 1^(2r) 000. Both lengths 2r+3.
    A, B, rows, anchors = [], [], [], []
    for j in range(1, 4):
        r = 3*16**j
        pos = 2*r
        gap = pos-len(A)
        need(gap >= 0 and gap % 3 == 0, "aligned F filler")
        filler = [1, 1, 0]*(gap//3)
        A.extend(filler); B.extend(filler)
        A.extend([1]*r+[0]+[1]*r+[0, 0])
        B.extend([1]*(2*r)+[0, 0, 0])
        anchors.append(len(A))
        rows.append({"r": r, "burst_time": pos,
                     "original_peak_score": 3*r-2*pos,
                     "companion_peak_score": 6*r-2*pos})
    A.extend([1, 1, 0]*4); B.extend([1, 1, 0]*4)
    apos = [i for i, b in enumerate(A) if b]
    bpos = [i for i, b in enumerate(B) if b]
    need(len(apos) == len(bpos), "same odd count")
    need(max(abs(a-b) for a, b in zip(apos, bpos)) == 1, "bounded odd-clock displacement")
    depths = [0]*(len(A)+1)
    scores = [0]*len(A)
    for i in range(len(A)-1, -1, -1):
        depths[i] = depths[i+1]+1 if A[i] else 0
        scores[i] = 3*depths[i]-2*i
    for t in anchors:
        need(depths[t] == 2 and max(scores[t:]) == scores[t], "finite shallow pd anchors")
    def seed(bits):
        p, c = 1, 0
        for t, bit in enumerate(bits):
            if bit:
                p, c = 3*p, 3*c+2**t
        return -c*pow(p, -1, 2**len(bits)) % 2**len(bits)
    precision = anchors[0]
    ra, rb = seed(A[:precision]), seed(B[:precision])
    residues = [(rb-2**s*ra) % 2**precision for s in range(18)]
    need(all(K >= 5*2**s for s, K in enumerate(residues)),
         "clock model does not refute full small-carry transfer")
    return {"bits_checked": len(A), "max_odd_clock_displacement": 1,
            "shallow_anchors": anchors, "bursts": rows,
            "carry_guard_precision": precision,
            "carry_residue_bit_lengths_for_s_0_through_17": [K.bit_length() for K in residues],
            "scope": "formal complete tapes; no ordinary positive realization asserted"}
