"""A formal expanding H2-to-H1 recoding with one-step odd-clock lag.

This checks finite prefixes of an explicitly defined infinite pair of words.
No ordinary infinite realizer of either word is asserted. The full statements
are proved in the linked claim proofs; a truncated envelope is not a complete certificate.
"""
from pathlib import Path
REPO = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
ASSETS = Path(__file__).resolve().parent.parent / 'assets'
OUTPUT = Path(__file__).resolve().parent.parent / 'output'
OUTPUT.mkdir(exist_ok=True)
import importlib.util
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('edit_guards', HERE / 'edit_guards.py')
edit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(edit)

def main():
    x, y, blocks = ([], [], [])
    for j in range(9):
        r = 14 * (1 << j)
        filler = [1, 1, 1, 0, 1, 1, 0] * (3 * r // 7)
        a = len(x)
        block_x = [1] * r + [0] + [1] * r + [0] + filler
        block_y = [0] + [1] * (2 * r) + [0] + filler
        if not len(block_x) == len(block_y) == 5 * r + 2:
            raise RuntimeError('len(block_x) == len(block_y) == 5 * r + 2')
        x.extend(block_x)
        y.extend(block_y)
        blocks.append(dict(index=j, start=a, depth=r, input_return=a + 2 * r + 1))
    X, Y = (edit.envelopes(x), edit.envelopes(y))
    if not all((sum(x[i:i + 3]) >= 2 for i in range(len(x) - 2))):
        raise RuntimeError('all((sum(x[i:i + 3]) >= 2 for i in range(len(x) - 2)))')
    odd_difference = 0
    for e, f in zip(x, y):
        odd_difference += f - e
        if not odd_difference in (-1, 0):
            raise RuntimeError('odd_difference in (-1, 0)')
    comparison = edit.compare(x, y, 3)
    if not (comparison['drawdown'] == 1 and (not comparison['guard_passes'])):
        raise RuntimeError("comparison['drawdown'] == 1 and (not comparison['guard_passes'])")
    tested = []
    for block in blocks[:-1]:
        a, r, t = (block['start'], block['depth'], block['input_return'])
        if not X[t] == 7:
            raise RuntimeError('X[t] == 7')
        if not min(Y[a:a + 5 * r + 2]) >= 2 * r - 6:
            raise RuntimeError('min(Y[a:a + 5 * r + 2]) >= 2 * r - 6')
        tested.append(dict(**block, truncated_input_D=X[t], truncated_output_D_at_return=Y[t], minimum_output_D_in_block=min(Y[a:a + 5 * r + 2]), proved_output_lower_bound=2 * r - 6))
    result = dict(kind='formal_words_only', blocks=blocks, tested_blocks=tested, length=len(x), drawdown=comparison['drawdown'], lag_min=comparison['lag_min'], lag_max=comparison['lag_max'], max_odd_prefix_count_difference=1, complete_input_D_at_each_return=7, source_realization='not supplied')
    (OUTPUT / 'guard_scope.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))
if __name__ == '__main__':
    main()
