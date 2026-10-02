"""Planted controls: mutate a copy of the author's main.py and record
whether the harness detects it. A 'REAL BUG' mutant makes the program
compute something the claim says is false; a 'NO-OP' mutant is provably
equivalent and SHOULD pass; a 'BENIGN' mutant changes a free choice."""
import subprocess, sys, os, tempfile
from pathlib import Path
R = str(Path(__file__).resolve().parents[7])   # repository root from this file's own location
src = open(f'{R}/collatz/theory/models_computation/L47_survival_sturmian_cocycle/evidence/main.py').read()
mutants = [
 ('M1 REAL BUG: M_1 drops the x=1 contribution g(e) (cocycle s==1 branch)',
  "new = tuple((g[e + 1] if e + 1 < len(g) else 0)\n                        + (g[e] if e < len(g) else 0)\n                        for e in range(len(g)))",
  "new = tuple((g[e + 1] if e + 1 < len(g) else 0)\n                        for e in range(len(g)))"),
 ('M2 REAL BUG: M_0 applied with M_1 shape (drop g(e-1) term)',
  "+ (g[e - 1] if 0 <= e - 1 < len(g) else 0)\n                        for e in range(len(g) + 1))",
  "for e in range(len(g) + 1))"),
 ('M3 REAL BUG: ones-count DP tests a+x >= nu(j) instead of nu(j+1)',
  "if a + x >= nu[j + 1]:", "if a + x >= nu[j]:"),
 ('M4 REAL BUG: semantic survival test against 2^(j-1) instead of 2^j',
  "if mpow <= (1 << j):\n                break", "if mpow <= (1 << (j - 1)):\n                break"),
 ('M5 REAL BUG: semantic sweep multiplies mpow on EVEN steps',
  "if n % 2 == 1:\n                mpow *= m", "if n % 2 == 0:\n                mpow *= m"),
 ('M6 REAL BUG: base vector g_1 = (1, 0) (explicit zero pad -> support width)',
  "vectors = [None, (1,)]", "vectors = [None, (1, 0)]"),
 ('M7 REAL BUG: nu_table off by one level (m^a > 2^(j+1))',
  "while mpow <= (1 << j):\n            a += 1\n            mpow *= m\n        nu.append(a)",
  "while mpow <= (1 << (j + 1)):\n            a += 1\n            mpow *= m\n        nu.append(a)"),
 ('M8 NO-OP (provable): nu_table uses >= (m^a >= 2^j)',
  "while mpow <= (1 << j):\n            a += 1\n            mpow *= m\n        nu.append(a)",
  "while mpow < (1 << j):\n            a += 1\n            mpow *= m\n        nu.append(a)"),
 ('M9 BENIGN: semantic representative s + 5*2^k instead of s + 2^k',
  "n = s + (1 << k)  # positive representative of the class", "n = s + 5 * (1 << k)"),
 ('M10 BENIGN by the claim itself: semantic sweep ignores b (always b=+1)',
  "n = t_step(n, m=m, b=b)", "n = t_step(n, m=m, b=1)"),
 ('M11 REAL BUG: semantic sweep uses the wrong multiplier (m+2) in the map',
  "n = t_step(n, m=m, b=b)", "n = t_step(n, m=m + 2, b=b)"),
 ('M12 REAL BUG: semantic sweep tests survival with m^a > 2^j replaced by m^a > 2^j - 1... i.e. >=',
  "if mpow <= (1 << j):\n                break", "if mpow < (1 << j):\n                break"),
]
for name, old, new in mutants:
    assert src.count(old) >= 1, name
    mut = src.replace(old, new, 1)
    path = os.path.join(tempfile.gettempdir(), 'l47_mutant.py')
    open(path, 'w').write(mut)
    env = dict(os.environ, PYTHONPATH=R, PYTHONDONTWRITEBYTECODE='1')
    p = subprocess.run([sys.executable, path, '--quick'], capture_output=True, text=True, env=env)
    fails = [l.strip() for l in p.stdout.splitlines() if '[FAIL]' in l]
    tail = p.stdout.strip().splitlines()[-1] if p.stdout.strip() else p.stderr.strip().splitlines()[-1]
    print(f'{name}\n    exit={p.returncode}  {tail}')
    for f in fails[:4]:
        print('      ', f)
os.remove(path)
