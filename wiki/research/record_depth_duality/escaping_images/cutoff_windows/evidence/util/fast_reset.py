"""Distinct native paths still have arbitrarily large valuation resets."""
import json
from pathlib import Path

def v2(x):
    return (x & -x).bit_length() - 1

def main():
    rows = []
    for B in (3, 5, 9, 17, 65, 129):
        x = (2 ** (B + 2) - 5) // 3
        path = [x, 2 * (2 ** B - 1), 2 ** B - 1]
        path += [3 ** j * 2 ** (B - j) - 1 for j in range(1, B + 1)]
        if not len(set(path)) == len(path):
            raise ValueError('failed exact obligation')
        if not all((y == ((3 * z + 1) // 2 if z & 1 else z // 2) for z, y in zip(path, path[1:]))):
            raise ValueError('failed exact obligation')
        if not (v2(path[0] + 1) == 1 and v2(path[2] + 1) == B):
            raise ValueError('failed exact obligation')
        if not sum((z & 1 for z in path[:-1])) == B + 1:
            raise ValueError('failed exact obligation')
        rows.append(dict(B=B, x=x, steps=B + 2, odd_inputs=B + 1, initial_credit=1, reset_credit=B))
    p = Path(__file__).resolve().parents[1] / 'output' / 'fast_reset.json'
    p.write_text(json.dumps(rows, indent=2) + '\n')
    print(json.dumps(rows, indent=2))
if __name__ == '__main__':
    main()
