"""One unchanged ordinary integer for each polynomial-module control."""
from checks import OUT, ROOT, require
from pathlib import Path
import json
from module_scale import run
HERE = Path(__file__).resolve().parent

def main():
    data = []
    for seed, base, toll in ((7, 3, 1), (27, 3, 1), (703, 3, 1), (5, 3, -1), (1, 5, 1)):
        x = seed
        runs = []
        banks = []
        for _ in range(30):
            y = (base - 2) * x + toll
            require(y > 0, 'module_controls: y > 0')
            d = (y & -y).bit_length() - 1
            runs.append(d)
            banks.append(y >> d)
            for _ in range(d):
                require(x % 2, 'module_controls: x % 2')
                x = (base * x + toll) // 2
            require(x % 2 == 0, 'module_controls: x % 2 == 0')
            x //= 2
        for j in range(len(runs) - 1):
            require(banks[j + 1] << runs[j + 1] + 1 == base ** runs[j] * banks[j] + toll, 'module_controls: banks[j + 1] << runs[j + 1] + 1 == base ** runs[j] * banks[j] + toll')
        for n in (6, 8):
            row = run(f'actual_{base}x{toll:+}_seed_{seed}', runs, n, base, toll, banks[0])
            data.append(row)
            print(row['summary'], flush=True)
            (OUT / 'module_controls.json').write_text(json.dumps(data, indent=1))
if __name__ == '__main__':
    main()
