"""Adversarial self-check of the shielded-supply DP against actual integer orbits.

The supply claim rests on a dynamic program I wrote in one pass, so it gets the
same treatment I gave the attack's code: an independent route to the same numbers.

Two checks:

  (1) DP vs direct word-by-word evaluation of the calculus (tests the DP's
      bookkeeping: run detection, exit clearances, the max(0, .) floor).
  (2) DP verdict vs the EXACT INTEGER ORBIT: for each word, solve 2-adically for
      an integer realizing  <pre-history word> + 1^Delta 0 + (1^D 0)^m,  compute
      D3 and the pd/compliance flags from the definitions (fresh_witness.py), and
      compare the harmlessness verdict on the pre-history anchors.

Check (2) is the one that matters: it tests the DP against arithmetic, not against
another reading of the same recursion.
"""

from itertools import product

from fresh_witness import anchors, d3_field, orbit_to_one
from shield_entropy import count_words


def direct_verdict(word, Delta, V):
    """Harmlessness of every anchor of `word`, by evaluating the calculus directly.

    `word` is in forward clock order, clocks 0..r-1; clock r starts a pd run of
    depth Delta, so D3 at clock r is 3*Delta.
    """
    r = len(word)
    d3 = [0] * (r + 1)
    d3[r] = 3 * Delta
    depth = [0] * r
    for j in range(r - 1, -1, -1):
        if word[j] == "1":
            depth[j] = (depth[j + 1] + 1) if (j + 1 < r and word[j + 1] == "1") else 1
            d3[j] = max(3 * depth[j], d3[j + 1] - 2)
        else:
            depth[j] = 0
            d3[j] = max(0, d3[j + 1] - 2)
    for j in range(r):
        if word[j] != "1":
            continue
        if j > 0 and word[j - 1] == "1":
            continue                              # not the anchor of its run
        delta = depth[j]
        exit_clock = j + delta
        Q = d3[exit_clock] if exit_clock <= r else 3 * Delta
        if not (Q > min(5 * delta, V)):
            return False
    return True


def realize(word):
    """Least positive integer whose first len(word) parity letters are `word`."""
    cands = [0]
    for k in range(len(word)):
        nxt = []
        for c in cands:
            for hi in (0, 1):
                y = c + (hi << k)
                z, ok = y, True
                for j in range(k + 1):
                    if (z % 2 == 1) != (word[j] == "1"):
                        ok = False
                        break
                    z = (3 * z + 1) // 2 if z % 2 else z // 2
                if ok:
                    nxt.append(y)
        cands = sorted(set(nxt))
    pos = [c for c in cands if c > 0]
    return min(pos) if pos else None


def orbit_verdict(word, Delta, D, m, V):
    """Harmlessness of the pre-history anchors of a real integer, from definitions."""
    full = word + "1" * Delta + "0" + ("1" * D + "0") * m
    x = realize(full)
    if x is None:
        return None
    xs, conv = orbit_to_one(x)
    ds, d3 = d3_field(xs)
    rows = anchors(xs, ds, d3, conv)
    r = len(word)
    # the shielding run must actually have depth Delta and be pd, else this
    # integer does not instantiate the DP's hypothesis
    shield = next((row for row in rows if row[0] == r), None)
    if shield is None or shield[1] != Delta or not shield[3]:
        return None
    for clk, dep, Q, is_pd in rows:
        if clk >= r:
            break
        if not (Q > min(5 * dep, V)):
            return False
    return True


def main():
    V, D, m = 27, 10, 3
    print("=== check 1: DP counts vs direct calculus evaluation of every word ===")
    ok1 = True
    for Delta in (6, 10, 15, 20):
        for r in range(2, 15):
            byodd = count_words(r, Delta, V)
            dp = sum(byodd.values())
            brute = 0
            for bits in product("01", repeat=r - 1):
                w = "".join(bits) + "0"           # w_{r-1} = '0' forced, as in the DP
                if direct_verdict(w, Delta, V):
                    brute += 1
            agree = dp == brute
            ok1 &= agree
            if r in (5, 10, 14):
                print(f"  Delta={Delta:3d} r={r:3d}: DP={dp:<8d} direct={brute:<8d}"
                      f" {'OK' if agree else 'MISMATCH'}")
    print(f"  check 1 over Delta in (6,10,15,20), r = 2..14: ALL AGREE = {ok1}")

    print()
    print("=== check 2: DP verdict vs exact integer orbits ===")
    tested = skipped = agree2 = 0
    for Delta in (6, 8):
        for bits in product("01", repeat=6):
            w = "".join(bits) + "0"
            dpv = direct_verdict(w, Delta, V)
            ov = orbit_verdict(w, Delta, D, m, V)
            if ov is None:
                skipped += 1
                continue
            tested += 1
            agree2 += (dpv == ov)
    print(f"  words tested against real orbits: {tested}"
          f"  (skipped {skipped}: shielding run's realized depth != Delta)")
    print(f"  verdicts agreeing: {agree2}/{tested}"
          f"  ALL AGREE = {agree2 == tested and tested > 0}")

    print()
    print(f"OVERALL: {'PASS' if ok1 and agree2 == tested and tested > 0 else 'FAIL'}")


if __name__ == "__main__":
    main()
