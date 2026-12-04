"""Exact tests: paired carries, stopping prefixes, and full guards.

These tests do not assert an infinite positive GE realization or a supplier.
All rational controls have odd denominator; positive finite realizers are
checked separately, from their complete parity cylinders.
"""

from fractions import Fraction as F

BLOCKS = ("1101110", "1110110")
CARRIES = (287, 251)
RESIDUES = (91, 39)
LAMBDA = F(243, 128)
CAP = F(287, 115)


def need(test, message):
    if not test:
        raise AssertionError(message)


def parity(x):
    x = F(x)
    need(x.denominator % 2 == 1, "odd denominator")
    return x.numerator % 2


def advance(x):
    return (3*x + 1)/2 if parity(x) else x/2


def data(word):
    p = c = 0
    for j, bit in enumerate(word):
        if bit == "1":
            p += 1
            c = 3*c + 2**j
    return p, c


def replay(source, word):
    x = F(source)
    for bit in word:
        need(parity(x) == int(bit), "actual parity replay")
        x = advance(x)
    p, c = data(word)
    need(2**len(word)*x - c == 3**p*source, "entire source guard")
    return x


def canonical(word):
    p, c = data(word)
    modulus = 2**len(word)
    n = (-c*pow(3**p, -1, modulus)) % modulus or modulus
    replay(n, word)
    return n


def paired(d, h, word):
    """h = 3**d*y-x, d = O(x)-O(y), at equal elapsed times."""
    side = ""
    for bit in word:
        b = int(bit)
        c = (b + parity(h)) % 2
        dd = d + b - c
        hh = (3**b*h + F(3)**dd*c - b)/2
        need(hh.denominator % 2 == 1, "paired carry remains dyadically integral")
        d, h = dd, hh
        side += str(c)
    return d, h, side


def rational_cycle(original, limit=1000):
    x = original + 1
    seen = {}
    states = []
    word = ""
    for t in range(limit):
        if x in seen:
            start = seen[x]
            cyc = word[start:]
            p, c = data(cyc)
            need(replay(x, cyc) == x, "exact rational cycle")
            return {"original": str(original), "side_start": str(original+1),
                    "transient": start, "period": t-start,
                    "cycle_start": str(x), "cycle_word": cyc,
                    "cycle_odds": p, "cycle_carry": c,
                    "transient_word": word[:start],
                    "cycle_clock": str(F(3**p, 2**len(cyc)))}
        seen[x] = t
        states.append(x)
        word += str(parity(x))
        x = advance(x)
    raise AssertionError("rational-control limit exhausted")


def stopped_atlas(n):
    """All odd lower sources, stopped at the first coefficient contraction.

    The finite successful stopping checks here are explicit, not a general
    stopping-time theorem. Prefix clocks and words are retained at every state.
    """
    atlas = {}
    stops = []
    for m in range(1, n, 2):
        x, p, carry, word = m, 0, 0, ""
        for t in range(10000):
            clock = F(3**p, 2**t)
            need(2**t*x-carry == 3**p*m, "atlas full incoming conductor")
            if clock < 1:
                stops.append({"source": m, "time": t, "endpoint": x,
                              "clock": str(clock)})
                break
            old = atlas.get(x)
            if old is None or clock > old[0]:
                atlas[x] = (clock, m, t, p, carry, word)
            bit = x % 2
            word += str(bit)
            if bit:
                p += 1
                carry = 3*carry + 2**t
                x = (3*x+1)//2
            else:
                x //= 2
        else:
            raise AssertionError("stopped atlas source did not contract within guard")
    return atlas, stops


def atlas_hits(n, word, ge=False):
    atlas, stops = stopped_atlas(n)
    x, p, carry = n, 0, 0
    hits = []
    visited_original = set()
    for t in range(len(word)+1):
        need(x not in visited_original, "tested original endpoints are nonrepeating")
        visited_original.add(x)
        a = F(3**p, 2**t)
        shifted = F(x+1)/a
        if ge:
            need(shifted < n+CAP, "GE shifted-completion cap")
        if n == 27:
            need(F(x)/a < 30, "27 full candidate-source cap through time 59")
        if x in atlas:
            clock, m, length, count, cv, w = atlas[x]
            if clock > a:
                need(2**length*x-cv == 3**count*m, "gain entire source guard")
                need(replay(m, w) == x, "gain actual replay")
                hits.append({"time": t, "endpoint": x, "donor": m,
                             "M": length, "P": count, "carry": cv,
                             "word": w, "Theta": str(clock/a)})
        if t == len(word):
            break
        bit = int(word[t])
        need(x % 2 == bit, "original word")
        if bit:
            p += 1
            carry = 3*carry + 2**t
            x = (3*x+1)//2
        else:
            x //= 2
    k = 0
    while n*LAMBDA**k <= max(atlas):
        k += 1
    return {"source": n, "through_time": len(word),
            "odd_sources": len(stops), "atlas_states": len(atlas),
            "max_state": max(atlas), "max_stop_time": max(z["time"] for z in stops),
            "GE_blocks_past_atlas_height": k if ge else None,
            "all_sources_contracted": True, "first_gain": hits[0] if hits else None}


def actual_word(n, length):
    x = n
    out = ""
    for _ in range(length):
        bit = x % 2
        out += str(bit)
        x = (3*x+1)//2 if bit else x//2
    return out


def main():
    result = {}
    first = []
    for i, w in enumerate(BLOCKS):
        d, h, side = paired(0, F(1), w)
        need((d, h) == ((2, F(5)) if i == 0 else (4, F(5))),
             "first GE block paired state")
        need(replay(RESIDUES[i]+1, side) ==
             (replay(RESIDUES[i], w)+h)/(F(3)**d), "paired physical identity")
        leading = 2 if i == 0 else 3
        lower = F(RESIDUES[i]+1, 2**leading)
        lower_word = "11100" if i == 0 else "10"
        stopped = replay(lower, lower_word)
        pp, cc = data(lower_word)
        need(stopped < lower < RESIDUES[i], "adjacent odd source truly descends")
        need(F(3**pp, 2**len(lower_word)) < 1, "adjacent odd source contracts")
        for u in (0, 1, 7, 100):
            original = RESIDUES[i] + 128*u
            odd_source = (original + 1) // 2**leading
            endpoint = replay(odd_source, lower_word)
            need(endpoint == (20 + 27*u if i == 0 else 4 + 12*u),
                 "parametric companion endpoint")
            need(endpoint < odd_source < original, "parametric smaller source")
            prefix_odds = 0
            for time, bit in enumerate(lower_word, 1):
                prefix_odds += int(bit)
                need((3**prefix_odds < 2**time) == (time == len(lower_word)),
                     "first companion coefficient contraction")
        first.append({"block": i, "side_word": side, "d": d, "h": str(h),
                      "leading_halvings": leading, "reduced_source": str(lower),
                      "reduced_word_to_contraction": lower_word,
                      "reduced_contraction_time": len(lower_word),
                      "reduced_endpoint": str(stopped)})
    result["first_block_pairing"] = first

    for c, w in zip(CARRIES, BLOCKS):
        need(replay(F(-c, 115), w) == F(-c, 115), "formal GE rational fixed point")
    cycles = [rational_cycle(F(-c, 115)) for c in CARRIES]
    for row in cycles:
        need(row["period"] == 27 and row["cycle_odds"] == 13,
             "same exact positive rational cycle")
        need(row["cycle_start"] == "77/115", "rational cycle entry")
        need(F(row["cycle_clock"]) < 1, "positive cycle contraction")
    result["rational_controls"] = cycles

    families = []
    for i, w in enumerate(BLOCKS):
        d, h = 0, F(1)
        side_word = ""
        records = {}
        for k in range(1, 85):
            d, h, side = paired(d, h, w)
            side_word += side
            need(h >= CAP + (5-CAP)*LAMBDA**(k-1), "raw carry growth")
            if k in (3, 30, 57, 84):
                records[k] = (d, h)
                original_word = w*k
                n = canonical(original_word)
                x = replay(n, original_word)
                y = replay(n+1, side_word)
                need(F(3)**d*y-x == h, "positive finite paired realizer")
                need(F(x, 1)/LAMBDA**k - n < CAP, "bounded original carry")
                families.append({"block": i, "k": k, "source": n,
                                 "d": d, "h": str(h),
                                 "original_carry": str(F(x, 1)/LAMBDA**k-n),
                                 "paired_over_clock": str(h/LAMBDA**k)})
        for k in (3, 30, 57):
            d0, h0 = records[k]
            d1, h1 = records[k+27]
            need(d1 == d0+44, "aligned rational-cycle count drift")
            # At block boundaries the formal original is the fixed point -c/115.
            center = F(CARRIES[i], 115)
            need(h1-center == 3**44*(h0-center), "exact 27-block carry growth")
    need(2**189 > 3**91, "normalized paired carry multiplier is greater than one")
    result["positive_finite_families"] = families
    result["normalized_growth_multiplier"] = str(F(2**189, 3**91))

    rows = [atlas_hits(39, BLOCKS[1], True), atlas_hits(91, BLOCKS[0], True),
            atlas_hits(4699, BLOCKS[0]*2, True), atlas_hits(27, actual_word(27, 59))]
    need(rows[0]["first_gain"] is None, "the complete lower atlas can miss a GE prefix")
    need(rows[1]["first_gain"]["donor"] == 27, "91 full guarded gain")
    need(rows[2]["first_gain"]["donor"] == 4399, "4699 unrestricted-count gain")
    need(rows[3]["first_gain"]["time"] == 59 and
         rows[3]["first_gain"]["donor"] == 15, "original 27 first gain preserved")
    result["stopped_atlas_tests"] = rows
    need((3*19+1)//2 == 29, "larger odd candidate 29 has a stronger head from 19")

    w39 = "110110110110110110110110101010110110101"
    v34 = "1111111111111111111101011000100100"
    source39 = 1065252552699
    donor39 = (source39-27)//32
    target39 = replay(source39, w39)
    need(replay(donor39, v34) == target39, "39-symbol full-guard calibration")
    op, _ = data(w39)
    vp, vc = data(v34)
    need(F(3**vp, 2**len(v34))/F(3**op, 2**len(w39)) == 32,
         "39-symbol relative clock")
    pp = 0
    for j, bit in enumerate(v34, 1):
        pp += int(bit)
        need(3**pp > 2**j, "39-symbol head is never pruned by coefficient contraction")
    result["39_symbol_head_retained"] = {"donor": donor39, "endpoint": str(target39),
                                         "carry": vc, "Theta": 32}

    # The new shifted-completion ceiling is three-plus-specific.
    need(F(3, 2)*(5+1) > 7+1, "minus control refutes unchanged J ceiling")
    need(F(5, 2)*(1+1) > 3+1, "five control refutes unchanged J ceiling")
    result["controls"] = {"minus_head": "5 -> 7, (3/2)*(5+1)=9 > 8",
                           "five_head": "1 -> 3, (5/2)*(1+1)=5 > 4",
                           "unchanged_J_ceiling_transfers": False}

    return result
