"""Replay an exact 26-site even-threshold counterexample, without searching."""
from io_paths import ASSETS, OUT, require
import json
from math import prod
from arithmetic import applyL, solveL, stab
row = json.loads((ASSETS / 'halving_counterexample.json').read_text())[0]
Q = tuple(row['Q'])
x = tuple(row['x'])
r = len(Q)
require(r == 26 and all((q > 0 and q % 2 == 0 for q in Q)), 'r == 26 and all((q > 0 and q % 2 == 0 for q in Q))')
require(prod(Q) - 3 ** r == 754810903, 'prod(Q) - 3 ** r == 754810903')
require(applyL(Q, 3, x) == (1,) * r, 'applyL(Q, 3, x) == (1,) * r')
require(all((v > 0 and v % 2 == 1 for v in x)), 'all((v > 0 and v % 2 == 1 for v in x))')
s, u = stab((2,) * r, Q, 3)
require(list(s) == row['s'] and list(u) == row['u'], "list(s) == row['s'] and list(u) == row['u']")
require(s != tuple((q // 2 for q in Q)), 's != tuple((q // 2 for q in Q))')
require(tuple(((v - 1) // 2 - z for v, z in zip(x, u))) == tuple(row['delta']), "tuple(((v - 1) // 2 - z for v, z in zip(x, u))) == tuple(row['delta'])")
require(sum((q & q - 1 != 0 for q in Q)) == 1 and Q[0] == 74, 'sum((q & q - 1 != 0 for q in Q)) == 1 and Q[0] == 74')
print('verified 26-site counterexample; first output', s[0], 'instead of', Q[0] // 2)
