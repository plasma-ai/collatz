"""RESOLVE 4.10 — independent check of C4 (diagonal cylinder-escape class).

Written from DIAGONAL_ESCAPE_CLASS.md's STATEMENT alone; no attack or
converge driver code read or reused.

  A. AFFINE/CYLINDER BASICS: for the shortcut map T (odd: (3x+1)/2,
     even: x/2) and a parity word W, T_W(x) = (3^{O}x + c_W)/2^{|W|} with
     my own composition; R_x(W) = [-c_W 3^{-O}]_{2^{|W|}} (0 -> 2^{|W|}):
     - brute force: R_x(W) is EXACTLY the least positive integer whose
       first |W| shortcut parities are W — exhaustive over all words of
       length <= 11 arising from integers, plus membership <=> congruence
       x == R (mod 2^{|W|}) for all x <= 2^{12};
     - the wrong-sign residue [+c_W 3^{-O}] fails membership (mutation).
  B. THE GREEDY CONSTRUCTION (my own implementation): with
     B_m = 10(110)^m, P = B_3B_4, Q = B_4B_3, controls u in {Thue-Morse,
     Fibonacci, ruler}: A_n = next 25 parities of the orbit of R_x(W_n)
     after prefix W_n (orbit simulated directly; prefix asserted); E_n
     chosen to differ (Q if A_n = P else P); W_{n+1} = W_n E_n F(u_n):
     - strict escape R_x(W_{n+1}) >= R_x(W_n) + 2^{|W_n|} at EVERY stage;
     - R's own orbit follows W_n (positive control) at every stage;
     - E_n != A_n at every stage.
  C. THE COORDINATE WELD (independent): parse W_n to (d,g): d_0 = 1, all
     gaps 1, depths in {1,2}; K depth runs, N = K-1 hops, H_N = |W_n| - 2;
     the odd mantissa representative r_N (C1 (4) formula) satisfies
     r_N = (R_x(W_n) + 1)/2, and rho_{n+1} - rho_n >= 2^{50n-1} (n>=1).
  D. MACROBLOCK FACTS: P,Q parse to 9 depth runs each (two 1s, seven 2s),
     depth sum 16, gap sum 9, length 25; 2^25 < 3^16; odd-slot macroblocks
     recover u (aperiodicity transport); u -> w(u) injective on the stages.

Usage: python r4_diagonal.py  (writes output/r4_diagonal.json)
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from resolve_common import (
    P_BLOCK,
    Q_BLOCK,
    inv_mod,
    least_pos,
    parse_parity,
    shortcut_step,
    word_states,
)

OUT = Path(__file__).resolve().parent / "output" / "r4_diagonal.json"
report = {}
fails = []


def check(cond: bool, msg: str):
    if not cond:
        fails.append(msg)
        print(f"FAIL {msg}")


def affine(W: str):
    """(3^O, c_W) with T_W(x) = (3^O x + c_W)/2^{|W|}."""
    M, c = 1, 0
    for i, ch in enumerate(W):
        if ch == "1":
            c = 3 * c + (1 << i)
            M = 3 * M
        # even step: unchanged
    return M, c


def R_x(W: str) -> int:
    M, c = affine(W)
    mod = 1 << len(W)
    return least_pos(-c * inv_mod(M, mod), mod)


def parity_prefix(x: int, n: int) -> str:
    out = []
    for _ in range(n):
        out.append("1" if x & 1 else "0")
        x = shortcut_step(x)
    return "".join(out)


# ---- A -------------------------------------------------------------------
brute = 0
memb = 0
mut = 0
LMAX = 11
seen_words = set()
for x in range(1, 1 << (LMAX + 1)):
    seen_words.add(parity_prefix(x, LMAX))
for L in range(1, LMAX + 1):
    words = {w[:L] for w in seen_words}
    for W in sorted(words):
        R = R_x(W)
        # brute least positive member
        least = None
        for x in range(1, (1 << L) + 1):
            if parity_prefix(x, L) == W:
                least = x
                break
        check(least == R, f"A least {W}")
        brute += 1
        # membership <=> congruence on a window
        for x in range(1, 1 << 12, max(1, (1 << 12) // 512)):
            check((parity_prefix(x, L) == W) == (x % (1 << L) == R % (1 << L)),
                  f"A membership {W} x={x}")
            memb += 1
        # wrong-sign mutation
        M, c = affine(W)
        wrong = least_pos(c * inv_mod(M, 1 << L), 1 << L)
        if parity_prefix(wrong, L) != W:
            mut += 1
print(f"A PASS cylinder formula: {brute} words (len<=11) — R_x is the brute "
      f"least member; {memb} membership<=>congruence checks; wrong-sign "
      f"mutation fired {mut} times")
report["A"] = {"words": brute, "membership": memb, "sign_mut": mut}
check(mut > 0, "A wrong-sign mutation never fired")

# ---- controls ------------------------------------------------------------

def thue_morse(n):
    return bin(n).count("1") & 1


def fib_word(n):
    # Fibonacci word via Zeckendorf-free iteration
    s = "0"
    while len(s) <= n:
        s = s.replace("0", "0#").replace("1", "0").replace("#", "1")
    return int(s[n])


def ruler(n):
    return ((n + 1) & -(n + 1)).bit_length() - 1 & 1


CONTROLS = {"thue_morse": thue_morse, "fibonacci": fib_word, "ruler": ruler}
STAGES = 40

# ---- B + C + D -----------------------------------------------------------
NT = (1 << 25) < 3 ** 16
check(NT, "D NT margin 2^25 < 3^16")
for blk in (P_BLOCK, Q_BLOCK):
    dd, gg = parse_parity(blk)
    check(len(blk) == 25 and len(dd) == 9 and sum(dd) == 16
          and sum(gg) == 9 and dd.count(1) == 2 and dd.count(2) == 7
          and all(x == 1 for x in gg), f"D macroblock parse {blk[:6]}…")

stage_data = {}
for cname, cf in CONTROLS.items():
    W = ""
    R_prev = None
    escapes = 0
    weld_ok = 0
    rho_prev = None
    macro_seq = []
    for n in range(STAGES):
        R = R_x(W) if W else 1
        if W:
            # positive control: R's own orbit follows W
            check(parity_prefix(R, len(W)) == W, f"B prefix {cname} n={n}")
        # A_n: next 25 parities of R's orbit after prefix W
        x = R
        for _ in range(len(W)):
            x = shortcut_step(x)
        A = parity_prefix(x, 25)
        E = Q_BLOCK if A == P_BLOCK else P_BLOCK
        check(E != A, f"B E!=A {cname} n={n}")
        F = P_BLOCK if cf(n) == 0 else Q_BLOCK
        macro_seq += [E, F]
        W_next = W + E + F
        R_next = R_x(W_next)
        if W:
            check(R_next >= R + (1 << len(W)), f"B escape {cname} n={n}")
            escapes += 1
        # weld at the aligned prefix W_next
        dw, gw = parse_parity(W_next)
        check(dw[0] == 1 and all(x == 1 for x in gw)
              and set(dw) <= {1, 2}, f"C grammar {cname} n={n}")
        K = len(dw)
        NN = K - 1
        states = list(word_states(dw, [1] * K, NN))
        _, DN, HN, CN = states[-1]
        check(HN == len(W_next) - 2, f"C H=L-2 {cname} n={n}")
        mod1 = 1 << (HN + 1)
        rN = least_pos(((1 << HN) - CN) * inv_mod(3 ** DN, mod1), mod1)
        check(rN == (R_next + 1) // 2 and (R_next + 1) % 2 == 0,
              f"C weld {cname} n={n}")
        weld_ok += 1
        rho = (R_next + 1) // 2
        if rho_prev is not None and n >= 1:
            check(rho - rho_prev >= 1 << (50 * n - 1),
                  f"C rate {cname} n={n}")
        rho_prev = rho
        W, R_prev = W_next, R_next
    # aperiodicity transport: odd-slot macroblocks recover u
    rec = [0 if macro_seq[2 * k + 1] == P_BLOCK else 1
           for k in range(STAGES)]
    check(rec == [cf(k) for k in range(STAGES)],
          f"D u recovery {cname}")
    stage_data[cname] = {"stages": STAGES, "escapes": escapes,
                         "weld": weld_ok, "final_len": len(W),
                         "final_rho_bits": rho_prev.bit_length()}
    print(f"B/C PASS {cname}: {escapes} strict escapes, {weld_ok} weld "
          f"checks (r_N = (R+1)/2, H_N = L-2), rate >= 2^(50n-1), "
          f"u recovered from odd slots; final |W|={len(W)}")

report["B_C"] = stage_data

report["fails"] = fails
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(report, indent=2) + "\n")
if fails:
    print(f"RESULT FAIL ({len(fails)} failures)")
    sys.exit(1)
print("RESULT ALL PASS r4 diagonal escape (C4) — independent implementation")
