"""Exact-integer check of the depth-mass keying law (the SPEC).

Checks, on real shortcut-T orbits:
  (1) THEOREM U per anchor hop: m'*2^(d'+g) == 3^d*m + (2^g - 1);
  (2) the mass window s*(i) = max{s <= i : 3^Phi(s) <= 2^Phi(i)};
  (3) the exact face m_i < 3^(D*) eventually-always (onset recorded);
  (4) the seed-free residue: eps = E * 2^(-K) mod 3^(D*) equals m_i on
      the exact face, with E = 2^K m_i - 3^(D*) m_s >= 0 (carry positivity);
  (5) the kappa-threshold certificates: 3^16 > 2^25 (kappa=5 dies at c=1),
      3^9 < 2^16 (kappa=4 survives at c=1).
Exact integer arithmetic only. Survived-probe language: proves nothing.
"""

def anchors(seed, n):
    x, out = seed, []
    for _ in range(n):
        d = ((x + 1) & -(x + 1)).bit_length() - 1  # v2(x+1)
        m = (x + 1) >> d
        v = 3**d * m - 1                            # even exit value
        g = (v & -v).bit_length() - 1               # v2(v)
        out.append((d, m, g))
        x = v >> g
    return out

fails = 0
for seed in (27, 703, 26623, 2**20 - 1, 9, 2**60 - 1):
    A = anchors(seed, 48)
    # (1) THEOREM U per hop
    for j in range(len(A) - 1):
        d, m, g = A[j]
        d2, m2, _ = A[j + 1]
        assert m2 * 2**(d2 + g) == 3**d * m + (2**g - 1), (seed, j)
    Phi = [0]
    for d, _, _ in A:
        Phi.append(Phi[-1] + d)
    face = []
    for i in range(1, len(A)):
        # (2) mass window
        s = max(s for s in range(i + 1) if 3**Phi[s] <= 2**Phi[i])
        D = Phi[i] - Phi[s]
        mi, ms = A[i][1], A[s][1]
        ok = mi < 3**D and s < i
        face.append(ok)
        if ok:
            # (4) composed identity + seed-free residue
            K = sum(A[j + 1][0] + A[j][2] for j in range(s, i))
            E = 2**K * mi - 3**D * ms
            if not (E >= 0 and E * pow(2, -K, 3**D) % 3**D == mi):
                print(f"FAIL residue seed={seed} i={i}")
                fails += 1
    # (3) eventually-always: onset = last failure + 1; tail must be all-face
    last_fail = max((i + 1 for i, ok in enumerate(face) if not ok), default=0)
    if not face[last_fail:]:
        print(f"FAIL no exact-face tail seed={seed}")
        fails += 1
    else:
        d0, m0, _ = A[0]
        print(f"seed={seed}: exact face from anchor {last_fail + 1} on "
              f"(bitlen(m0)+d0 = {m0.bit_length() + d0}); "
              f"{len(face) - last_fail} tail windows, eps==m_i on all")

# (5) kappa certificates
assert 3**16 > 2**25, "kappa=5 certificate"
assert 3**9 < 2**16, "kappa=4 certificate"
print("kappa certificates: 3^16 > 2^25 (kappa=5 dies at c=1); "
      "3^9 < 2^16 (kappa=4 survives)")
print("ALL PASS" if fails == 0 else f"{fails} FAILURES")
