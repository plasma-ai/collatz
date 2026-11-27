"""Exact counterchecks for supplier primitivity and formal H1 density."""
from proof_checks import require, checker
import json
import math
from pathlib import Path
b1, b2 = ((2, 2), (3, -1))
require(b1[0] + 3 * b1[1] == 8, 'b1[0] + 3 * b1[1] == 8')
require(b2[0] + 3 * b2[1] == 0, 'b2[0] + 3 * b2[1] == 0')
require(abs(b1[0] * b2[1] - b1[1] * b2[0]) == 8, 'abs(b1[0] * b2[1] - b1[1] * b2[0]) == 8')
n1 = sum((x * x for x in b1))
n2 = sum((x * x for x in b2))
dot = sum((x * y for x, y in zip(b1, b2)))
require(n1 <= n2 and 2 * abs(dot) <= n1, 'n1 <= n2 and 2 * abs(dot) <= n1')
require(math.gcd(*b1) == 2, 'math.gcd(*b1) == 2')
require(all((u * u + v * v >= n1 for u in range(-8, 9) for v in range(-8, 9) if (u or v) and (u + 3 * v) % 8 == 0)), 'all((u * u + v * v >= n1 for u in range(-8, 9) for v in range(-8, 9) if (u or v) and (u + 3 * v) % 8 == 0))')
guard = tuple((y - x for x, y in zip(b1, b2)))
require(guard == (1, -3), 'guard == (1, -3)')
