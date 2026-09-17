"""L247 leg 2 — the seven committed exhibits, rebuilt and re-verified.

Rebuilds all seven chains (r in {1, 2, 3, 5, 8, 12, 16}) with the fresh
constructor in l247lib (author's deterministic search policy, fresh
code), then attacks:

 a. Forward verification of EVERY hop link by the one-shot affine-window
    evaluation (different arithmetic route than the author's repeated
    single-step check).  Failing input: any link where the affine
    composition disagrees with iterated T, or hop(x_i) != x_{i+1}.
 b. Endpoint classes: both ends == 2 mod 4 with read vector
    (1, 0, 0, 0, 0); every chain element >= 2^60.  Failing input: an
    endpoint off-class or an element below the floor.
 c. Committed envelope: start bitlens 85/131/199/445/1372/6193/28836;
    r = 12, 16 starts reproduce the committed sha256 digests.  Failing
    input: any bitlen or digest mismatch (deterministic spec drift).
 d. Cross-check against L559's displayed exhibit numerics: terminal
    point AND whole-chain minimum z = 1351079888211148762 for every
    chain; M'_1 = 19346080282258185306036310 =
    2 * 9673040141129092653018155; M'_r = 9673040141129092653018155 for
    r in {2,3,5,8,12,16}; M'_16 < 2^85 (so no exhibit applies at any
    n0 > 2^85 — threshold honesty).  Failing input: any validity point
    below the stated M'_r or any mismatch with the displayed constants.
 e. Landing empirics: max deep run <= 2 (live 27<32 assertion), l-bumps
    <= 1, z-attempts <= 12.  Failing input: any statistic exceeding the
    card's stated envelope.

Exact arithmetic only.  Runtime ~1 min (28836-bit chain).  Rerun:
  $PLASMA_PY l247_fixtures.py
"""

import hashlib
import sys

from l247lib import (Legs, N0, build_chain_ladder, hop_affine, reads)

# sha256 digests of the computed r = 12, 16 chain-start integers (expected
# values of the deterministic constructor, not digests of any file)
DIGEST_R12 = "a8a45118202e281876d06d64b6d46f2b5d1d27874e3fadc9e936ebd0815e1472"
DIGEST_R16 = "822c595e2f8629222776c6ab12a1a25607c4cb2b1dc774a0eb27cf9686efe52a"
ENVELOPE = {1: 85, 2: 131, 3: 199, 5: 445, 8: 1372, 12: 6193, 16: 28836}
Z_STAR = 1351079888211148762
M1 = 19346080282258185306036310
MR = 9673040141129092653018155

L = Legs()
stats = {"max_deep": 0, "max_l": 0, "max_z_attempts": 0}
chains = {}
for r in (1, 2, 3, 5, 8, 12, 16):
    chains[r] = build_chain_ladder(r, N0, stats)

for r, chain in chains.items():
    ok = len(chain) == r + 1
    ok = ok and all(hop_affine(chain[i]) == chain[i + 1]
                    for i in range(len(chain) - 1))
    ok = ok and chain[0] % 4 == 2 and chain[-1] % 4 == 2
    ok = ok and reads(chain[0]) == (1, 0, 0, 0, 0)
    ok = ok and reads(chain[-1]) == (1, 0, 0, 0, 0)
    ok = ok and all(x >= N0 for x in chain)
    ok = ok and chain[0].bit_length() == ENVELOPE[r]
    L.check(f"r = {r}: affine-forward-verified, ends 2 mod 4 with reads "
            f"(1,0,0,0,0), floor 2^60, start bitlen {chain[0].bit_length()} "
            f"= committed {ENVELOPE[r]}", ok)


def sha_int(x):
    return hashlib.sha256(
        x.to_bytes((x.bit_length() + 7) // 8, "big")).hexdigest()


L.check("r = 12 and r = 16 chain starts reproduce the committed sha256 "
        "digests",
        sha_int(chains[12][0]) == DIGEST_R12
        and sha_int(chains[16][0]) == DIGEST_R16)

ok_z = all(c[-1] == Z_STAR and min(c) == Z_STAR for c in chains.values())
L.check("every chain has terminal point AND whole-chain minimum "
        f"z = {Z_STAR} (L559's displayed constant)", ok_z)

mprime = {r: min(c[:-1]) for r, c in chains.items()}
L.check(f"M'_1 = {mprime[1]} equals the displayed "
        f"{M1} = 2 * {MR}",
        mprime[1] == M1 and M1 == 2 * MR)
L.check("M'_r = 9673040141129092653018155 for every r in "
        "{2, 3, 5, 8, 12, 16}",
        all(mprime[r] == MR for r in (2, 3, 5, 8, 12, 16)))
L.check("M'_16 < 2^85: the finite inventory reaches no threshold above "
        "2^85 (all-threshold language must cite H_Fa only)",
        mprime[16] < (1 << 85))

L.check(f"landing empirics: max deep run {stats['max_deep']} <= 2, "
        f"l-bumps {stats['max_l']} <= 1, z-attempts "
        f"{stats['max_z_attempts']} <= 12",
        stats["max_deep"] <= 2 and stats["max_l"] <= 1
        and stats["max_z_attempts"] <= 12)

sys.exit(L.finish())
