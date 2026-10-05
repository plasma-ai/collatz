#!/usr/bin/env python3
"""Check the proof-page Remark (not in the statement): for branch nodes m == 1 (mod 3),
n = (m-1)/3 mod 3^j is determined by m mod 3^{j+1}, and NOT by m mod 3^j in general;
an even backward step 2m mod 3^j is determined by m mod 3^j.  Exact, j = 1..5."""
import sys
ok = True
for j in range(1, 6):
    M, Mj = 3 ** (j + 1), 3 ** j
    # determined by m mod 3^{j+1}: compare m and m + k*3^{j+1}
    for m in range(4, 4 + 6 * M, 3):          # m == 1 mod 3
        for k in range(1, 4):
            ok &= ((m - 1) // 3) % Mj == ((m + k * M - 1) // 3) % Mj
            ok &= (2 * m) % Mj == (2 * (m + k * Mj)) % Mj
    # NOT determined by m mod 3^j: exhibit m, m + 3^j (both == 1 mod 3 as 3 | 3^j)
    m = 4
    ok &= (m % Mj == (m + Mj) % Mj) and (((m - 1) // 3) % Mj != ((m + Mj - 1) // 3) % Mj)
print('remark holds j=1..5' if ok else 'REMARK FAILS')
sys.exit(0 if ok else 1)
