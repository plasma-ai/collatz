"""Exact swap failures of the retained 41-term halted function."""
from functools import lru_cache
import importlib.util
import json
from replay import D, ROOT, S
from validation import require


def main():
    chapter = ROOT / 'wiki/theory/models_computation'
    helper = chapter / 'L10949_coupled_reader_bank_separators/evidence/util/body_readout.py'
    spec = importlib.util.spec_from_file_location('retained_body_readout', helper)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    cert = json.loads((chapter / 'L10950_arithmetic_product_finite_payers/evidence/assets/unit_arithmetic_primal.json').read_text())
    weights = list(map(int, cert['weights']))
    names = cert['features']
    require(len(names) == len(weights) == 41 and min(weights) >= 0, 'retained 41-term definition')
    @lru_cache(None)
    def value(n):
        if n == 1:
            return 0
        result = 1
        for nm, w in zip(names, weights):
            v = module.raw(n, 1, tuple(nm[1]))
            if nm[0] == 'pair':
                v *= module.raw(S(n), 1, tuple(nm[2]))
            else:
                require(nm[0] == 'base', 'retained feature kind')
            result += w * v
        return result
    rows = json.loads((D / 'joint_rows.json').read_text())[405:]
    failed = [r for r in rows if value(r['source']) - value(r['target']) < r['margin']]
    require(len(rows) == 889 and len(failed) == 613, 'previous fit swap failures')
    require(sum(r['j'] > r['r'] for r in failed) == 278, 'long first-run failures')
    require((failed[0]['source'], failed[0]['target']) == (2729, 2047), 'first previous-fit counterexample')
    require(S(2729) == 2047 and value(2729) <= value(2047), 'literal negative drop')
    print('Retained 41-term fit: 613/889 swap failures, first 2729 -> 2047', flush=True)


if __name__ == '__main__':
    main()
