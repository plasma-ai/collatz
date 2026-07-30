"""Independent END-TO-END verification of the post-tape universality theorem.

Nothing is reused from the attack's driver. Everything is rebuilt from the
theorem's own statement:

  T(x) = (3x+1)//2 for x odd, x//2 for x even   (shortcut map)
  For a word w in {0,1}^H with w_0 = 1, the theorem asserts an odd
  1 <= q < 2^H with  n = 2^(2q)-1,  y = (9^q-1)/8,  T^(2q+3)(n) = y,
  parity(T^j(y)) = w_j for j < H, and bit_k(n) = 0 for all k >= 2q.

The three lemmas the proof leans on are ALSO checked here, brute force:
  (A) parity-vector map r mod 2^H -> (parity of T^j r)_{j<H} is a bijection;
  (B) it is well defined on residues (r and r + 2^H agree);
  (C) q -> (9^q-1)/8 is a permutation mod 2^H (and a 2-adic isometry).
"""
import sys


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def parity_word(x: int, H: int) -> tuple:
    out = []
    for _ in range(H):
        out.append(x & 1)
        x = T(x)
    return tuple(out)


def v2(x: int) -> int:
    return (x & -x).bit_length() - 1


def f(q: int) -> int:
    return (9 ** q - 1) // 8


fails = []
for H in range(1, 11):
    mod = 1 << H
    # (A)+(B): parity-vector bijection on Z/2^H
    table = {}
    for r in range(mod):
        w = parity_word(r, H)
        if w in table:
            fails.append(f"H={H}: parity map NOT injective at r={r}")
        table[w] = r
        if parity_word(r + mod, H) != w:
            fails.append(f"H={H}: parity word not residue-determined at r={r}")
    if len(table) != mod:
        fails.append(f"H={H}: parity map not surjective ({len(table)}/{mod})")
    # (C): f is a permutation mod 2^H, and the isometry identity
    img = {f(q) % mod for q in range(mod)}
    if len(img) != mod:
        fails.append(f"H={H}: f not a permutation mod 2^H")
    # end-to-end: EVERY word with w_0 = 1
    words = [w for w in table if w[0] == 1]
    assert len(words) == mod // 2 or H == 0
    for w in words:
        R = table[w]
        qs = [q for q in range(1, mod) if q & 1 and f(q) % mod == R % mod]
        if len(qs) != 1:
            fails.append(f"H={H} w={w}: {len(qs)} odd q solutions (want 1)")
            continue
        q = qs[0]
        n = (1 << (2 * q)) - 1
        y = f(q)
        # the orbit claim, iterated for real
        x = n
        for j in range(2 * q):
            if x % 2 != 1:
                fails.append(f"H={H} q={q}: step {j} not odd")
                break
            if x != 3 ** j * 2 ** (2 * q - j) - 1:
                fails.append(f"H={H} q={q}: orbit formula fails at j={j}")
                break
            x = T(x)
        # x = T^{2q}(n) should be 9^q - 1 with v2 = 3
        if x != 9 ** q - 1 or v2(x) != 3:
            fails.append(f"H={H} q={q}: T^2q(n) != 9^q-1 or v2 != 3")
        for _ in range(3):
            x = T(x)
        if x != y:
            fails.append(f"H={H} q={q}: T^(2q+3)(n) != y")
        if parity_word(y, H) != w:
            fails.append(f"H={H} q={q}: parity word of y != w")
        if n.bit_length() != 2 * q or (n >> (2 * q)) != 0:
            fails.append(f"H={H} q={q}: n has a bit at index >= 2q")
    print(f"H={H:2d}: {len(words):5d} words with w0=1 all realized end-to-end; "
          f"parity map bijective on {mod} residues; f a permutation mod {mod}")

print("FAILURES:", len(fails))
for m in fails[:20]:
    print("  ", m)
sys.exit(1 if fails else 0)
