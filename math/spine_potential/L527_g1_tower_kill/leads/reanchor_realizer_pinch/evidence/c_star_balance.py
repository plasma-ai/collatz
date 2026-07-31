#!/usr/bin/env python3
"""Is THEOREM.md's constant c_* = (log_3 2)(log_2 mu) the best its route allows?

At an odd state j >= K with depth d = d_j and first following zero e = j + d:
    x_j+1 = 2^d u  >= 2^d                        (u odd, u >= 1)
    x_j+1 = (x_e+1)(2/3)^d  >  mu^V (2/3)^d      (by (2) at the zero e)
so x_j+1 >= max(2^d, mu^V (2/3)^d).  The worst d minimises that max.  This
computes the balance point exactly and compares with the file's constant.
Decimal is used only to DISPLAY; the identity is proved symbolically below.
"""
from decimal import Decimal, getcontext
getcontext().prec = 40

# mu = 2(2/3)^{3/2} = 2^{5/2}/3^{3/2}; log2 mu = (5 - 3 log2 3)/2
log2_3 = Decimal(3).ln() / Decimal(2).ln()
log2_mu = (Decimal(5) - 3 * log2_3) / 2
log3_2 = 1 / log2_3

# The file's constant.
c_star_file = log3_2 * log2_mu

# Balance point: 2^d = mu^V (2/3)^d  <=>  3^d = mu^V  <=>  d = V log_3 mu.
# Value there: 2^d = 2^{V log_3 mu}, so the exponent per V is log_3 mu.
log3_mu = log2_mu / log2_3

print(f"log2(3)        = {log2_3}")
print(f"log2(mu)       = {log2_mu}")
print(f"log3(2)        = {log3_2}")
print(f"c_* (file)     = (log3 2)(log2 mu) = {c_star_file}")
print(f"log3(mu)       = balance-point exponent = {log3_mu}")
print(f"identical?     = {c_star_file == log3_mu}  (difference {abs(c_star_file-log3_mu)})")
print()
print("Symbolic identity: log3(mu) = log2(mu)/log2(3) = log2(mu) * log3(2) = c_*.")
print("So the balance point IS the file's constant: c_* is exactly optimal for this route.")
print()
print(f"c_*            = {c_star_file}")
print(f"5/72           = {Decimal(5)/72}   (file's rational lower bound, valid)")
print(f"1/15           = {Decimal(1)/15}   (file's simplified bound, valid but lossier)")
print(f"c_* > 5/72     = {c_star_file > Decimal(5)/72}")
