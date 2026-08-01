"""(E-F2c): what decides r^+ at an event (CONVERGE 125.2 NEW-6).

`v_2(9^n - 1) = 3 + v_2(n)` gives `ord(9 mod 2^k) = 2^{k-3}` for `k >= 3`.
Hence `9^h mod 2^{2rho+1}` depends only on `h mod 2^{2rho-2}`, so

    r^+ = rho   is decided by  ( a mod 2^{2rho+1},  h mod 2^{2rho-2} ),

and when `2 rho <= 3 + v_2(h)` it collapses to a congruence on `a` alone:
`a = 1 + 2^{2rho} (mod 2^{2rho+1})` when `2rho < 3 + v_2(h)`, and `a = 1
(mod 2^{2rho+1})` at the equality `2rho = 3 + v_2(h)`.

Exact integers only; all decisions modular.
"""

import sys

MAXRHO = 6


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def main() -> int:
    # 1. ord(9 mod 2^k) = 2^{k-3}: checked by the two-sided power test, not by a
    #    linear search (the order is astronomically large for k near 40).
    for k in range(3, 64):
        M = 1 << k
        assert pow(9, 1 << (k - 3), M) == 1, k
        if k > 3:
            assert pow(9, 1 << (k - 4), M) != 1, k
    print("ord(9 mod 2^k) = 2^{k-3} verified for 3 <= k < 64")

    # 2. (a mod 2^{2rho+1}, h mod 2^{2rho-2}) decides whether v_2(9^h a - 1) = 2rho.
    for rho in range(1, MAXRHO + 1):
        k, per = 2 * rho + 1, max(1, 1 << (2 * rho - 2))
        M = 1 << k
        table, bad = {}, 0
        for a in range(1, M, 2):
            for h in range(1, per * 2 + 1):
                m = (pow(9, h, M) * a - 1) % M
                val = (m != 0 and v2(m) == 2 * rho)
                key = (a, h % per)
                if key in table and table[key] != val:
                    bad += 1
                table[key] = val
        assert bad == 0, rho
        print(f"  rho={rho}: modulus 2^{k}, h-period {per}, "
              f"{len(table)} classes, {sum(table.values())} admitting, "
              f"inconsistencies {bad}")

    # 3. the collapse when 2rho <= 3 + v_2(h).
    collapse = 0
    for rho in range(1, MAXRHO + 1):
        k = 2 * rho + 1
        M = 1 << k
        for a in range(1, M, 2):
            for h in range(1, 260):
                if 2 * rho > 3 + v2(h):
                    continue
                m = (pow(9, h, M) * a - 1) % M
                got = (m != 0 and v2(m) == 2 * rho)
                want = (a == 1 + (1 << (2 * rho))) if 2 * rho < 3 + v2(h) else (a == 1)
                assert got == want, (rho, a, h, m)
                collapse += 1
    print(f"collapse to an a-congruence when 2rho <= 3+v_2(h): {collapse} (a,h) pairs")
    print("RESET READOUT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
