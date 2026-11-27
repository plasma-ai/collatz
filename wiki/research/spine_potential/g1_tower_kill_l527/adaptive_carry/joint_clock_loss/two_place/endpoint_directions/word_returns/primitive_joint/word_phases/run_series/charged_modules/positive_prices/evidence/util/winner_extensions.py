"""Retain each newly selected polynomial on longer compatible prefixes."""
from checks import OUT, ASSETS, require
from pathlib import Path
import json
import sys
HERE = Path(__file__).resolve().parent
from positive_compression import selected
from module_scale import schedules
from polynomial_module import inspect

def main():
    old = json.loads((OUT / 'isotropic_choices.json').read_text())
    words = schedules()
    words['ladder'] = [4 + j for j in range(51)]
    out = []
    for z in old:
        if z['n'] != 6:
            continue
        name = z['schedule']
        (AA, BB, ss, Vs), idx, ok = selected(words[name], 6)
        require(ok and idx == z['indices'], "winner_extensions: ok and idx == z['indices']")
        P = list(map(int, z['best']['best']['coefficients']))
        rows = []
        for h in (2 * idx[-1], len(AA) - 1):
            K = Vs[h] + 1
            rho = ((1 << Vs[h]) - BB[h]) * pow(AA[h], -1, 1 << K) % (1 << K)
            require((rho - int(z['rho'])) % (1 << z['K']) == 0, "winner_extensions: (rho - int(z['rho'])) % (1 << z['K']) == 0")
            p = inspect(P, rho, K)
            require(p['nu'] == z['best']['best']['nu'] < z['K'], "winner_extensions: p['nu'] == z['best']['best']['nu'] < z['K']")
            rows.append(dict(last_index=h, K=K, nu=p['nu'], H=p['H'], margin=p['margin_per_degree']))
        out.append(dict(schedule=name, polynomial=P, rows=rows))
    (OUT / 'winner_extensions.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))
if __name__ == '__main__':
    main()
