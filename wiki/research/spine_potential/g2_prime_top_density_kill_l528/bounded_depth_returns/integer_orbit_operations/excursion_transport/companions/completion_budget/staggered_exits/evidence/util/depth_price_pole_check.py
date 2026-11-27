"""Replay complete original pole words for the inverse-price credit bound."""

from fractions import Fraction as F
from pathlib import Path
import json

from depth_forest_arithmetic import full_depth, valuation
from depth_forest_potential import phi, need


HERE = Path(__file__).resolve().parent.parent/"output"
ROOT = next(p for p in Path(__file__).resolve().parents if (p/"pyproject.toml").is_file())
PINS = ROOT/'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/evidence/assets/inverse_words.json'


def forward(n, word=None, length=None):
    p, x = F(1), n
    for j in range(len(word) if word is not None else length):
        odd = x % 2
        if word is not None:
            need(odd == int(word[j]), 'retained word is not literal')
        p *= F(3 if odd else 1, 2)
        x = (3*x+1)//2 if odd else x//2
    return x, p


def check(source, word, root_price, label):
    u, p = forward(source, word=word)
    D0, d0 = full_depth(u), valuation(u+1, 2)
    x, D, d, price = u, D0, d0, root_price
    states = [(x, D, d, price)]
    for bit in reversed(word):
        if bit == '1':
            need(x % 3 == 2, 'retained inverse guard')
            x = (2*x-1)//3
            d += 1
            price *= F(2, 3)
        else:
            x *= 2
            d = 0
            price *= 2
        D = max(3*d, D-2)
        need(valuation(x+1, 2) == d, 'retained inverse depth')
        states.append((x, D, d, price))
    need(x == source and price == root_price/p, 'complete original inverse word')
    need(full_depth(source) == D, 'retained full source envelope')
    H = max(row[3] for row in states)
    A, R = F(6, 5), F(3, 2)
    C0 = max(R**d0*A**D0, R**((12*d0+4)//5))
    S = F(0)
    for xx, DD, dd, pp in states:
        S += 1/pp
        Q = (pp/H)**3*phi(DD, dd)
        need(Q**10 <= C0**10*(H*S)**9, 'retained-word credit inequality')
    need(S == F(4*u+2)/root_price-F(4*source+1)/price,
         'exact affine telescope with initial reciprocal price')
    B = F(u+1)/root_price
    need(S < 4*B, 'complete original normalized credit budget')
    return dict(label=label, source=str(source), endpoint=str(u), word=word,
                root_D=D0, root_depth=d0, source_D=D, source_depth=d,
                initial_price=str(root_price), final_price=str(price),
                peak_price=str(H), peak_over_initial=str(H/root_price),
                normalized_root_budget=str(B), full_source_cost=str(F(u+1)/p),
                accepted_9_10=price <= F(9, 10), reciprocal_sum=str(S),
                C0=str(C0), checked_vertices=len(states))


def main():
    records = []
    for row in json.loads(PINS.read_text()):
        x, px = forward(1173343695007, length=row['t'])
        y, _ = forward(938243579647, length=row['r'])
        endpoint, multiplier = forward(row['source'], word=row['word'])
        need(endpoint == y and multiplier == F(row['multiplier']), 'retained endpoint')
        # This tests the new credit bound at the exact endpoint ratio,
        # not the old positive-gap optimization.
        root_price = F(y+1, x+1)*px
        record = check(row['source'], row['word'], root_price,
                       f"original input t={row['t']}, companion r={row['r']}")
        record['old_positive_gap_acceptance'] = row['accepted']
        if row['accepted']:
            need(record['accepted_9_10'], 'old cap lost under smaller endpoint slope')
        need(F(record['normalized_root_budget']) == F(x+1)/px,
             'original input prefix was omitted')
        records.append(record)
    expensive = check(1053000319, '111111101101110001011110010',
                      F(37179, 16384), 'L4515 expensive intermediate excursion')
    need(expensive['endpoint'] == '3039493405' and
         F(expensive['peak_price']) == F(51, 2) and
         F(expensive['final_price']) == F(139264, 177147),
         'retained expensive excursion changed')
    records.append(expensive)
    report = dict(records=records,
                  total_vertices=sum(row['checked_vertices'] for row in records),
                  scope='Finite original-source words only; no branch or exit supplier.')
    (HERE/'depth_price_pole_check.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(dict(total_vertices=report['total_vertices'],
                          words=len(records),
                          prices=[dict(label=row['label'], peak=row['peak_price'],
                                       final=row['final_price']) for row in records])))


if __name__ == '__main__':
    main()
