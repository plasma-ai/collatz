"""A source-conditioned odd-prime repair of the last negative shadow.

The guard 103 | x0+17 is imposed on an ordinary finite lift and retained.
It is not claimed to occur on an arbitrary fixed source.  The source paid
by A(x)=-17+9(x+17)/206 stays fixed across each forty-cut test.
"""
import json
from fractions import Fraction as F
from pathlib import Path

from .paid_chain import trajectory
from .arithmetic import data, need, residue, step
from .phase_change import prefix_word

HERE = Path(__file__).resolve().parents[1] / 'output'


def main():
    old = json.loads((HERE/'phase_change.json').read_text())
    pre = prefix_word()
    q, O, C = data(pre)
    P0 = F(3**O,2**q)
    alpha = F(9,206)
    need(-17+alpha*(F(-1801,9)+17) == -25,
         'negative binary shadow maps to the other cycle phase')
    output = []
    for f in old['failed_guard_fixtures']:
        word = f['word']
        base, unit = residue(word), 1 << len(word)
        # Exact endpoint congruence, no random search or unrecorded lift.
        xbase = (3**O*base+C)//2**q
        xstep = 3**O*(unit//2**q)
        lift = (-(xbase+17)*pow(xstep,-1,103)) % 103
        if lift == 0:
            lift = 103
        n = base+lift*unit
        cuts = [q+11*k for k in range(40)]
        xs, Dx, infox = trajectory(n,cuts)
        x0 = xs[q][0]
        need((x0+17)%206 == 0, 'actual odd-prime and binary guards')
        m = -17+9*((x0+17)//206)
        need(0 < m < n, 'one original smaller ordinary companion')
        ys, Dy, infoy = trajectory(m,[11*k for k in range(40)])
        old_m = (9*x0-247)//16
        _, old_D, old_info = trajectory(old_m,[11*k for k in range(40)])
        need(infox['reached_one'] and infoy['reached_one'] and old_info['reached_one'],
             'these recorded fixtures are convergent')
        rows = []
        for k,t in enumerate(cuts):
            x,y = xs[t][0],ys[11*k][0]
            need(y == -17+9*((x+17)//206), 'same affine bank at each input cycle')
            need((x+17)%206 == 0, 'guard carried by the actual orbit')
            px,py = P0*F(2187,2048)**k,F(2187,2048)**k
            delta = 16*(alpha-1)
            need(F(y+1)/py == alpha*P0*F(x+1)/px+delta/py,
                 'full original completion identity')
            need(F(y+1)/py < F(9,10)*F(x+1)/px, 'strict original cap')
            need(Dx[t] == 12 and xs[t][2] == 4, 'full input pd guard')
            need(old_D[11*k] >= 33*f['r']-852+22*k,
                 'the old affine output still fails on this same new lift')
            rows.append(dict(k=k,input_cut=t,output_cut=11*k,
                             full_input_D=Dx[t],full_output_D=Dy[11*k],
                             old_output_full_D=old_D[11*k],
                             output_bits=y.bit_length()))
        output.append(dict(r=f['r'],word=word,lift=lift,source=str(n),
                           companion=str(m),input_trajectory=infox,
                           output_trajectory=infoy,rows=rows))
        print(json.dumps(dict(r=f['r'],lift=lift,bits=n.bit_length(),
                              maximum_output_D=max(a['full_output_D'] for a in rows),
                              minimum_output_bits=min(a['output_bits'] for a in rows),
                              cuts=len(rows))),flush=True)
    (HERE/'odd_guard.json').write_text(json.dumps(dict(
        slope=str(alpha),normalized_coefficient=str(alpha*P0),
        required_guard='103 divides x0+17 at the fixed input entry',
        fixtures=output),indent=2)+'\n')


if __name__ == '__main__':
    main()
