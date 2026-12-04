"""Test a symbolic mixed-exit/falling-tail continuation with one initial bank."""
from fractions import Fraction as F
import json

from mixed_bank import native_prefix_with_exit
from source_clock_checks import need, v2
from mixed_families import controls


def examine(p):
    word, h = native_prefix_with_exit(p)
    need(p+5 >= 2**h, 'MC2 checked for this actual stopped prefix')
    L = (p+5).bit_length()
    K = 3*(p+5)+12*L+36
    n = p
    x = F(1)
    t = 0
    min_slack = F(K-8*(n.bit_length()-1))-x*(n+1)
    for a in word:
        need(v2(3*n+1) == a, 'native mixed prefix including exit')
        n = (3*n+1) >> a
        x *= F(2**a, 3)
        t += 1
        min_slack = min(min_slack, K-t-8*(n.bit_length()-1)-x*(n+1))
    q, lam, exit_t = n, x, t
    W = lam*(q-1)
    base_clock = t+8*(q.bit_length()-1)
    tail = 0
    rising = False
    while n != 1:
        a = v2(3*n+1)
        oldW = x*(n-1)
        oldmass = x*(n+1)
        if a == 1:
            n = (3*n+1) >> a
            x *= F(2,3)
            t += 1
            need(x*(n+1) == oldmass, 'one rising edge preserves matched mass')
            need(t+8*(n.bit_length()-1) <= base_clock+11, 'tail and rise clock')
            rising = True
            min_slack = min(min_slack, K-t-8*(n.bit_length()-1)-x*(n+1))
            break
        n = (3*n+1) >> a
        x *= F(2**a,3)
        t += 1
        tail += 1
        need(x*(n-1) <= oldW <= W, 'same-original falling reserve')
        need(x*(n+1) <= F(8,3)*W, 'terminal-inclusive mass')
        need(t+8*(n.bit_length()-1) <= base_clock+2, 'falling-tail clock')
        min_slack = min(min_slack, K-t-8*(n.bit_length()-1)-x*(n+1))
    need(min_slack >= 0, 'one initial continued bank')
    renewal_need = F(t)+3*x*(n+5)+12*(n+5).bit_length()+36
    old_clock_need = F(t)+3*x*(n+5)+12*L+36
    return {'p':p, 'h':h, 'exit_time':exit_t, 'exit':q, 'falling_steps':tail,
            'one_rise_paid':rising, 'final_time':t, 'final':n,
            'min_slack':str(min_slack), 'K':K, 'x_final':str(x),
            'renewal_need':str(renewal_need),
            'old_clock_renewal_need':str(old_clock_need),
            'renewal_certificate_fails':n != 1 and renewal_need > K}


def normal_form_domain():
    # Counterexample to ADVANCE's unrestricted positive-z formulation of Q.
    z = 1
    digits = []
    for _ in range(16):
        digits.append(z % 8)
        z = 9*(z//8)
    need(digits == [1]+[0]*15 and z == 0, 'positive-z domain counterexample')
    return {'z0':1, 'digits':digits, 'z1':0,
            'excluded_native_condition':'z0=27(p+5)/4, p positive odd and an infinite word'}


def main():
    fixtures = [27,41]+[((1 << (6*k+2))-13)//9 for k in range(1,25)]
    fixtures += [(-19*pow(11,-1,1<<d))%(1<<d) for d in (8,16,32,64)]
    rows = [examine(p) for p in fixtures]
    scan = [examine(p) for p in range(3,8192,2)]
    nine = next(row for row in scan if row['p'] == 9)
    need(nine['renewal_need'] == '422/3' and nine['old_clock_renewal_need'] == '386/3'
         and nine['K'] == 126, 'two exact renewal failures at the same native source')
    control = controls()
    need([c['D'] for c in control] == [4,2224,-36,-48], 'four native control offsets')
    for c in control:
        p = c['p']
        K = 3*(p+5)+12*(p+5).bit_length()+36
        laps = (K-8*(p.bit_length()-1))//c['lap_time']+1
        n = p
        for _ in range(laps*c['lap_time']):
            raw = c['multiplier']*n+c['offset']
            n = raw >> v2(raw)
        need(n == p, 'native repeated control laps')
        clock = laps*c['lap_time']+8*(p.bit_length()-1)
        need(clock > K, 'finite bank does not pay unbounded laps')
        c.update({'K':K, 'laps':laps, 'clock':clock})
    print(json.dumps({'fixtures':rows, 'scan_count':len(scan),
                      'scan_hits_one':sum(r['final']==1 for r in scan),
                      'scan_rise_paid':sum(r['one_rise_paid'] for r in scan),
                      'max_tail':max(r['falling_steps'] for r in scan),
                      'renewal_certificate_failures':sum(r['renewal_certificate_fails'] for r in scan),
                      'first_renewal_failure':next(r for r in scan if r['renewal_certificate_fails']),
                      'domain_counterexample':normal_form_domain(),
                      'controls':control}, indent=2))


if __name__ == '__main__':
    main()
