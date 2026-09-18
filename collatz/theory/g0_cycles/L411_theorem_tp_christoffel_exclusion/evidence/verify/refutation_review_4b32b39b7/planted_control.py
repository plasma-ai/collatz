"""Attack (4): planted control on the author's program.  Import its functions from the
frozen extraction, then (a) confirm its check fires on a word that IS an integer cycle
word (01, 011, the 17-cycle word), and (b) run a patched copy of main() whose
christoffel() is replaced for one slope by an integer-cycle word, to see RED / exit 1.
"""
import importlib.util, sys, io, contextlib
from math import gcd
spec = importlib.util.spec_from_file_location("author_main", sys.argv[1])
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)

for w in [(0, 1), (0, 1, 1), (1, 1, 1, 1, 0, 1, 1, 1, 0, 0, 0), (0, 0, 1), (0, 1, 0, 1, 1)]:
    for c in (1, -1):
        rho, d = M.rho_d(w, c)
        fires = gcd(abs(rho), abs(d)) > abs(d) // 2
        print(f"author check on {''.join(map(str,w))} c={c:+d}: rho={rho} d={d} fires={fires}")

# planted: make slope 3/2 return the 17-cycle rotation 01110001111 (11 letters, 7 ones) -- not
# Christoffel, but the program trusts christoffel(); the concatenation with a same-sign partner
# is not itself an integer word, so instead plant directly: make christoffel(1,1) return (0,1)
# unchanged but christoffel(1,2) return the word (0,1,1)... D(011)=-1, D(01)=+1 -> filtered out.
# Cleanest plant: override rho_d so that for one specific (m,n)=(1,1) word it returns (d, d).
orig_rho_d = M.rho_d
def planted_rho_d(w, c):
    rho, d = orig_rho_d(w, c)
    if len(w) == 5 and w == (0, 0, 1, 0, 1):    # 001 . 01 with m=n=1, a real grid case
        return d, d                              # pretend D | rho
    return rho, d
M.rho_d = planted_rho_d
sys.argv = ["main.py"]
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    rc = M.main()
out = buf.getvalue()
print("planted run exit code:", rc)
print(out.strip().splitlines()[0][:120])
print(out.strip().splitlines()[-1])
