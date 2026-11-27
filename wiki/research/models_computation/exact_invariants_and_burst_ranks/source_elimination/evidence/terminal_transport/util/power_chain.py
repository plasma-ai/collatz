"""First test of unpriced finite waypoints between power companions."""
import json
import sys
import random
from pathlib import Path

HERE = Path(__file__).resolve().parents[1] / "output"
from terminal_panel import T, require, affine


def chain(residue, bits, gaps):
    modulus=2**bits
    unit=3**(2*gaps)
    U=residue+modulus*((-residue)*pow(modulus,-1,unit)%unit)
    if U==0:U+=modulus*unit
    ns=[U//3**(2*j)-1 for j in range(gaps+1)]
    require(all(n>0 and n%2==0 for n in ns),'positive native representative')
    words=['' for n in ns]
    matched=[None]*gaps
    for t in range(bits+1):
        forms=[affine(w) for w in words]
        for j in range(gaps):
            if matched[j] is not None:continue
            a,b,d=forms[j];aa,bb,dd=forms[j+1]
            if 9*a==aa and b-a==bb-aa:
                require(ns[j]==ns[j+1] and d==dd,'literal edge merger')
                matched[j]=t
        if all(t is not None for t in matched):
            require(len(set(ns))==1,'finite path composes by deterministic continuation')
            a,b,d=forms[0];aa,bb,dd=forms[-1]
            require(3**(2*gaps)*a==aa and b-a==bb-aa and d==dd,
                    'full-gap exact merger identity')
            return {'edge_clocks':matched,'clock':t,'source_word':words[0],
                    'final_word':words[-1],'residue':residue,'bits':bits,
                    'shifted_carry':b-a,'source_odds':words[0].count('O')}
        if t==bits:break
        for j,n in enumerate(ns):
            words[j]+='O' if n%2 else 'E'
            ns[j]=T(n)
    return None


def main():
    data = json.loads((HERE.parent/'assets/power_chain.json').read_text())
    rows = data['rows']
    require(len(rows) == 9, 'complete retained nine search panels')
    required = [('fifteen', m) for m in (1, 2, 3)] + [('thirtythree', m) for m in (1, 2, 3)] + [('fifteen_extended', m) for m in (3, 4, 5)]
    require([(r['seed'], r['half_gap_count']) for r in rows] == required,
            'specified source panels and gaps')
    for row in rows:
        inputs = row['attempted_guards']
        require(len(inputs) == row['tested_lifts'] and len(inputs) > 0,
                'every attempted guard is retained')
        found = None
        for j, inp in enumerate(inputs):
            bits, residue = inp['bits'], inp['residue']
            require(isinstance(bits, int) and 0 < bits <= 56 and
                    isinstance(residue, int) and 0 <= residue < 2**bits,
                    'exact finite binary input domain')
            found = chain(residue, bits, row['half_gap_count'])
            if found is not None:
                require(j == len(inputs)-1, 'discovery stops at the first certificate')
        require(found == row['first_certificate'], 'fresh replay of retained mathematical certificate or finite null')
    (HERE/'power_chain.json').write_text(json.dumps(data, indent=2)+'\n')
    print('Replayed', sum(len(r['attempted_guards']) for r in rows),
          'retained guards; finite nulls remain unclassified beyond their bounds')


if __name__=='__main__':main()
