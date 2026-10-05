"""Exact witness that the U' fence is saturable at the word level.

Constructs a sawtooth schedule word (depth-feasible chunked climb to a growing
peak, all-0 descent to a tame trough, depth-<=2 reset at each trough) and
verifies EXACTLY (integer arithmetic only):

  W1  cofinal W-tameness: A(N) <= 2^W (W = 2) at every trough;
  W2  escape: peak A strictly increases cycle over cycle;
  W3  U'-immunity: consecutive Sturmian-language violations (00 or 111 --
      at slope beta in (1/2, 2/3) the language contains neither) are never
      more than Lambda_min = 35 = Lambda(3,2) apart, so NO clean (defect-
      free vs the language) run of length >= Lambda(k) exists at any rung:
      neither Theorem U nor Corollary U' ever fires, at any scale/intercept;
  W4  the F-D graded-budget arithmetic: #{odd j < p : A(j) <= theta} within
      5 theta x_r p^{1/9} at theta in {4, 16}, x_r = 27;
  W5  every trough reset has word-level depth <= 2 (the word-class
      dictionary v2(x+1) = remaining-1-run length);
  W6  Theorem-A periodic-window immunity (value-consistency): for every
      supercritical rung with h <= 84 and EVERY rotation phase, every
      maximal defect-free aligned window [s, s+L) of the schedule satisfies
      2^L <= D * (A(s) x_r) + c_max exactly (A(s) x_r lower-bounds the
      value of any germ realizing the schedule's A-ledger, P >= 1), so
      L261 Theorem A at d = 0 excludes no realizer of the schedule at its
      own values. At (1054,665) an aligned window would need >= 1040
      violation-free letters, excluded by W3's gap already.

The schedule is a WORD-LEVEL object (the clause-(iii) countermodel ledger's
own currency; per-prefix integer realizability is L582, cited). It does NOT
verify L581's S-escape clause (S's definition lives on L581's pages) -- named
as the funder's first check if the contiguity pose is ever re-opened.
"""

import hashlib
import json
import sys
from math import gcd
from pathlib import Path

W = 2
XR = 27
HORIZON = 200_000
OUTDIR = Path(__file__).resolve().parent

# --- build the sawtooth -------------------------------------------------------
letters = bytearray()
peak_bits = 6.0
peaks, troughs = [], []
O = 0
P3 = 1              # 3^O
P2 = 1              # 2^N, N = len(letters)

while len(letters) < HORIZON:
    # climb: depth-feasible chunks — each 1-run length <= bit_length(A*x_r) - 1
    shift = 2 ** int(peak_bits)
    while P3 <= P2 * shift:                     # A <= 2^peak_bits
        cap = max(2, ((P3 * XR) // P2).bit_length() - 1)
        for _ in range(cap):
            letters.append(1)
            P2 <<= 1
            O += 1
            P3 *= 3
        letters.append(0)                       # chunk spacer
        P2 <<= 1
    peaks.append((O, len(letters)))
    apx = (P3 // P2).bit_length()               # >= log2 A at the peak
    shiftW = 2 ** W
    while P3 > P2 * shiftW:                     # descend to tame
        letters.append(0)
        P2 <<= 1
    troughs.append((O, len(letters)))
    letters.append(1)                           # depth-<=2 reset: "1 0"
    P2 <<= 1
    O += 1
    P3 *= 3
    letters.append(0)
    P2 <<= 1
    peak_bits = max(peak_bits * 1.25, apx + 4)  # next peak strictly higher

word = bytes(letters[:HORIZON])
p = len(word)
fails = []
schedule_path = OUTDIR / "schedule.bin"
schedule_path.write_bytes(word)
schedule_sha256 = hashlib.sha256(word).hexdigest()
print(f"schedule.bin sha256 prefix {schedule_sha256[:8]}")
TRACKED = OUTDIR.parent / "e4_res_composition" / "assets" / "schedule.bin"
word_equals_tracked = word == TRACKED.read_bytes()
print(f"word equals the tracked {TRACKED.name}: {word_equals_tracked}")

# --- W1 ------------------------------------------------------------------------
tame = sum(1 for (Ot, Nt) in troughs if Nt <= p and 3 ** Ot <= 2 ** (Nt + W))
inh = sum(1 for (_, Nt) in troughs if Nt <= p)
ok = tame == inh and tame >= 10
print(f"{'PASS' if ok else 'FAIL'} W1 cofinal tameness: {tame}/{inh} troughs exactly tame (A <= 2^{W})")
fails += [] if ok else ["W1"]

# --- W2 ------------------------------------------------------------------------
ok, ncyc = True, 0
for i in range(1, len(peaks)):
    O1, N1 = peaks[i - 1]
    O2, N2 = peaks[i]
    if N2 > p:
        break
    ncyc = i + 1
    if not (3 ** O2 * 2 ** N1 > 3 ** O1 * 2 ** N2):
        ok = False
print(f"{'PASS' if ok else 'FAIL'} W2 escape: peak A strictly increases across {ncyc} cycles")
fails += [] if ok else ["W2"]

# --- W3 ------------------------------------------------------------------------
LAMBDA_MIN = 35
viol = [i for i in range(p - 2)
        if (word[i] == 0 and word[i + 1] == 0)
        or (word[i] == 1 and word[i + 1] == 1 and word[i + 2] == 1)]
gaps = [viol[0] + 3] + [viol[j + 1] - viol[j] + 3 for j in range(len(viol) - 1)] + [p - viol[-1]]
maxgap = max(gaps)
ok = maxgap < LAMBDA_MIN
print(f"{'PASS' if ok else 'FAIL'} W3 U'-immunity: max violation gap {maxgap} < Lambda_min = {LAMBDA_MIN}")
fails += [] if ok else ["W3"]
# Exhaust the advertised length-35 window family rather than relying only on
# the equivalent violation-gap summary.
windows_checked = 0
clean_windows = 0
for start in range(p - LAMBDA_MIN + 1):
    windows_checked += 1
    segment = word[start:start + LAMBDA_MIN]
    has_violation = (
        b"\x00\x00" in segment
        or b"\x01\x01\x01" in segment
    )
    if not has_violation:
        clean_windows += 1
ok_windows = windows_checked == 199_966 and clean_windows == 0
print(f"{'PASS' if ok_windows else 'FAIL'} W3 exhaustive windows: "
      f"{windows_checked} length-35 windows checked, clean={clean_windows}")
fails += [] if ok_windows else ["W3-windows"]

# --- W4 ------------------------------------------------------------------------
P3c, P2c, low4, low16 = 1, 1, 0, 0
for b in word:
    if b:
        # The L581 set is measured at the pre-step altitude A(j).
        if P3c <= 4 * P2c:
            low4 += 1
        if P3c <= 16 * P2c:
            low16 += 1
        P3c *= 3
    P2c <<= 1
p19 = 0
while (p19 + 1) ** 9 <= p:
    p19 += 1
for theta, cnt in ((4, low4), (16, low16)):
    budget = 5 * theta * XR * p19
    okt = cnt <= budget
    fails += [] if okt else ["W4"]
    print(f"{'PASS' if okt else 'FAIL'} W4 graded budget theta={theta}: low-odd {cnt} <= {budget}")

# --- W5 ------------------------------------------------------------------------
ok = all(word[Nt] == 1 and word[Nt + 1] == 0 for (_, Nt) in troughs if Nt + 2 <= p)
print(f"{'PASS' if ok else 'FAIL'} W5 every trough reset has word-level depth <= 2")
fails += [] if ok else ["W5"]

# --- W6 periodic-window immunity ------------------------------------------------
# prefix ones counts for exact A(s) = 3^{ones(s)} / 2^s
ones_prefix = [0] * (p + 1)
for n, b in enumerate(word):
    ones_prefix[n + 1] = ones_prefix[n] + b

RUNGS = [(1, 1, 2), (3, 2, 8), (19, 12, 65), (84, 53, 485)]   # (h, q, h')
for (h, q, hp) in RUNGS:
    assert gcd(h, q) == 1
    D = 3 ** q - 2 ** h
    C = bytes(((2 * q * (n + 1) - 1) // (2 * h)) - ((2 * q * n - 1) // (2 * h))
              for n in range(h))
    cs = []
    for rsh in range(h):
        wrot = C[rsh:] + C[:rsh]
        onepos = [j for j, bb in enumerate(wrot) if bb]
        cs.append(sum(3 ** (q - 1 - i) * 2 ** j for i, j in enumerate(onepos)))
    cmax = max(cs)
    worst = None          # (margin_sign, L, s)
    ok = True
    for ph in range(h):
        # walk maximal aligned runs of word vs C^inf at phase ph
        s = None
        for n in range(p + 1):
            aligned = n < p and word[n] == C[(ph + n) % h]
            if aligned and s is None:
                s = n
            elif not aligned and s is not None:
                L = n - s
                if L >= 5:
                    # safe iff 2^L <= D * A(s) * XR + cmax, A(s) = 3^Os / 2^s
                    Os = ones_prefix[s]
                    lhs = 2 ** L * 2 ** s
                    rhs = D * (3 ** Os) * XR + cmax * 2 ** s
                    if lhs > rhs:
                        ok = False
                        worst = (L, s)
                s = None
    print(f"{'PASS' if ok else 'FAIL'} W6 rung ({h},{q}): no Theorem-A fire on any maximal "
          f"aligned window at the schedule's own A-values"
          + (f" — FIRST FIRE L={worst[0]} s={worst[1]}" if worst else ""))
    fails += [] if ok else [f"W6({h},{q})"]

completed_cycles = inh
pins = {
    "schedule_sha256_prefix_72335028": schedule_sha256.startswith("72335028"),
    "word_equals_tracked_schedule_bin": word_equals_tracked,
    "completed_cycles_23": completed_cycles == 23 and ncyc == 23,
    "windows_checked_199966": windows_checked == 199_966,
    "clean_windows_zero": clean_windows == 0,
    "repaired_low4_82": low4 == 82,
    "repaired_low16_196": low16 == 196,
    "budget4_1620": 5 * 4 * XR * p19 == 1620,
    "budget16_6480": 5 * 16 * XR * p19 == 6480,
}
for name, passed in pins.items():
    print(f"{'PASS' if passed else 'FAIL'} PIN {name}")
    if not passed:
        fails.append(f"PIN:{name}")

verdict = {
    "schedule_sha256_prefix": schedule_sha256[:8],
    "digest_note": (
        "schedule_sha256_prefix is the first eight hex characters of the SHA-256 "
        "of the computed 200,000-symbol schedule word, which equals the tracked "
        "e4_res_composition/assets/schedule.bin"
    ),
    "horizon": p,
    "peaks_constructed": len(peaks),
    "completed_cycles": completed_cycles,
    "w2_completed_cycles": ncyc,
    "windows_checked": windows_checked,
    "clean_windows": clean_windows,
    "low_odd_counts": {"4": low4, "16": low16},
    "budgets": {"4": 5 * 4 * XR * p19, "16": 5 * 16 * XR * p19},
    "floor_p_to_one_ninth": p19,
    "pins": pins,
    "failures": fails,
    "scope": (
        "Word-level schedule only; no fixed integer realizer; "
        "(RES) is not settled."
    ),
}
(OUTDIR / "verdict.json").write_text(
    json.dumps(verdict, indent=2, sort_keys=True) + "\n",
    encoding="utf-8",
)
print(f"\n{'ALL PASS' if not fails else 'FAILURES: ' + ','.join(fails)} "
      f"(horizon {p}, {completed_cycles} completed cycles)")
sys.exit(1 if fails else 0)
