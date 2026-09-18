"""Why did mutant right_endpoint_rule stay green?  Compare its block SET
with the original's; and add a mixed rule (y = -1 or y = 0 -> 1) that
is not the value of the window map on any cell."""
import sys, importlib.util
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[7] /
                'collatz/theory/models_computation/'
                'L497_m3_survival_growth_floor/evidence'))
import main as author
MUTANT = sys.argv[1] if len(sys.argv) > 1 else str(
    Path(__file__).resolve().parent / 'mutants' / 'right_endpoint_rule.py')
spec = importlib.util.spec_from_file_location('mut', MUTANT)
mut = importlib.util.module_from_spec(spec); spec.loader.exec_module(mut)
for m, L in [(3, 64), (5, 64), (3, 512), (5, 256)]:
    a = author.interval_blocks(m, L); b = mut.interval_blocks(m, L)
    same_set = set(a) == set(b)
    same_order = a == b
    # the left-limit block at breakpoint index c equals the right-limit
    # block at the previous breakpoint in circle order: check rotation
    print('m=%d L=%d: mutant set == original set: %s; same order: %s; mutant is original rotated by one: %s'
          % (m, L, same_set, same_order, b == a[-1:] + a[:-1]))
