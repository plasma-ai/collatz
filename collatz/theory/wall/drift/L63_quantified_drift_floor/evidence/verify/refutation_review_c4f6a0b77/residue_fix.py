import pathlib
import sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[8]))  # repository root
from tools import collatz_c
def rides_100(n, m):
    for _ in range(m):
        if n % 2 == 0: return False
        n = collatz_c(n)
        if n % 4 != 0: return False
        n //= 4
    return True
ok = True
for m in range(1, 8):
    mod = 4 ** m
    for n in range(1, 4 * mod, 2):
        if rides_100(n, m) != (n % mod == 1): ok = False; print("mismatch", m, n)
print("prefix (100)^m (length 3m) realized iff n = 1 mod 4^m, m<=7:", ok)
# 37th symbol onward for 2^25+1 after (100)^12
n = 2**25 + 1
w = []
for _ in range(42):
    w.append(1 if n % 2 else 0); n = collatz_c(n)
print("itinerary of 2^25+1, first 42 symbols:", "".join(map(str, w)))
print("prefix (100)^12 =", "".join(map(str, w[:36])) == "100"*12, "; (100)^13 prefix =", "".join(map(str, w[:39])) == "100"*13)
