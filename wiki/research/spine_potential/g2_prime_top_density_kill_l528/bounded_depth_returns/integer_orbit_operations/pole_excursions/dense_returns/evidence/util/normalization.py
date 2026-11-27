"""Exact normalization anatomy; no infinite-source or speed claim."""
from fractions import Fraction
from pathlib import Path
import json

from .arithmetic import need, ASSETS, OUT

def normalize(r):
    d, b, t, odd = r, 65 * 3**r - 64, 0, 0
    crossing = None
    while d:
        e = b & 1
        nxt = (b - 49 * e * 3**(d-e)) // 2
        if crossing is None and nxt < 0:
            crossing = {'time': t+1, 'd': d-e, 'numerator': str(-nxt),
                        'odd_count':odd+e}
            need(e == 1 and -49*3**(d-1) < 2*nxt < 0,
                 'crossing is into (0,1/2)')
        b, d = nxt, d-e
        t += 1
        odd += e
        if d:
            need(b % 3 != 0 and b != 0, 'denominator still reduced at 3')
        if crossing is None and b > 0:
            need(2**t * b <= 65*3**r-64, 'negative numerator bound')
    need(odd == r, 'exactly r input ones')
    return {'r':r, 'length':t, 'B':b, 'crossing':crossing}


def crossing_formula(r):
    need(r >= 7, 'crossing formula range')
    c, delta = (73,6) if r % 2 else (121,7)
    j = r-delta
    q = c*3**(j+1)-1
    h = (q & -q).bit_length()-1
    need(h >= 3 and j % 2 == 1 and j >= 1, 'crossing parameters')
    numerator = (49*2**h-3*c)*3**j+1
    need(numerator % 2**(h+1) == 0, 'binomial crossing division')
    p = numerator//2**(h+1)
    need(0 < 2*p < 49*3**j, 'positive crossing in (0,1/2)')
    need((p*2**(h+7)-64) % 3**j == 0, 'whole inherited unit')
    return {'time':h+7,'d':j,'numerator':str(p),'odd_count':delta}


def positive_clearing(p, j):
    steps = 0
    while j:
        e = p & 1
        p = (p+49*e*3**(j-e))//2
        j -= e
        steps += 1
    return steps,p


def edge(d, b, f):
    e = b & 1
    dd = d+f-e
    need(dd >= 0, 'positive exponent region')
    num = 3**f*b + 64*f - 49*e*3**dd
    need(num % 2 == 0, 'edge division')
    return dd, num//2, e


def resonant_state(h):
    # 49 is 1 modulo 8, hence a unique exponent k modulo 2^(h-3)
    # has 9^k = 49^(-1) modulo 2^h. Lift one bit at a time.
    k = 0
    for j in range(3, h):
        if (49*pow(9, k, 1 << (j+1))-1) % (1 << (j+1)):
            k += 1 << (j-3)
        need((49*pow(9,k,1 << (j+1))-1) % (1 << (j+1)) == 0,
             'one-bit lift')
    d = 2*k
    if d < h:
        d += 1 << (h-2)
    need((49*pow(3,d,1 << h)-1) % (1 << h) == 0, 'resonance')
    return d


def main():
    cert = json.loads((ASSETS/'dense_return_certificate.json').read_text())
    cover = {z['residue']:z for z in cert['cover']}
    core = {z['B']:z for z in cert['core']}
    records = []
    for r in range(1, 1001):
        z = normalize(r)
        if r >= 7:
            need(z['crossing'] == crossing_formula(r), 'two-template crossing')
            cross = z['crossing']
            g, pfinal = positive_clearing(int(cross['numerator']),cross['d'])
            need(cross['time']+g == z['length'] and pfinal == -z['B'],
                 'positive clearing reconstruction')
        b, c = z['B'], 0
        while abs(b) > cert['radius']:
            row = cover[b % (1 << cert['length'])]
            b = (3**row['odd']*b + row['C']) // (1 << cert['length'])
            c += cert['length']
        c += len(core[b]['input'])
        z['closure'] = c
        records.append(z)

    # A universal bounded-window controller cannot force any decrease of d.
    # Verify all words through length 10 for one resonant state. For every
    # horizon H, take h=H+6 and q=49*3^d = 1 mod 2^h. At B=-2^(H+6),
    # y=qx/64-2^H; x starts with six even steps and its next H parity bits
    # equal y's. The initial B is a ternary unit and the shadow is positive.
    H = 10
    d0 = resonant_state(H+6)
    b0 = -(1 << (H+6))
    need(b0 % 3 != 0 and 0 < -2*b0 < 49*3**d0, 'positive reduced shadow')
    frontier = {(d0, b0, '', '')}
    by_depth = []
    for length in range(1, H+1):
        nxt = set()
        for d,b,u,v in frontier:
            for f in (0,1):
                dd,bb,e = edge(d,b,f)
                uu,vv = u+str(e),v+str(f)
                need(uu == ('0'*6+vv)[:length], 'six-step delayed parity')
                need(dd >= d0, 'no exponent descent at any prefix')
                nxt.add((dd,bb,uu,vv))
        frontier = nxt
        by_depth.append({'length':length,'words':len(nxt),
                         'min_delta_d':min(d-d0 for d,_,_,_ in nxt),
                         'max_delta_d':max(d-d0 for d,_,_,_ in nxt)})

    # Merely keeping the unit congruence and a compact positive crossing
    # interval still does not prove a fast return. This is deliberately NOT
    # the canonical crossing: its exact binomial coefficient fails.
    j = 513
    r = j+7
    M = (3**j).bit_length()-1
    t = M+6
    p = pow(2,-M,3**j)
    need(0 < p < 3**j and p % 3 != 0, 'positive reduced guarded numerator')
    need((p*2**t-64) % 3**j == 0, 'countercontrol unit guard')
    need(2*(t+j) > 5*r, 'even the minimal remaining length breaks bound')
    need(2**t <= 65*3**r-64, 'countercontrol pre-crossing time bound')
    actual = crossing_formula(r)
    need(actual['time'] != t or actual['numerator'] != str(p),
         'countercontrol is not the actual source')
    gfalse, pfalse = positive_clearing(p,j)
    jpower = 1000
    mpower = (3**jpower).bit_length()-1
    gpower, ppower = positive_clearing(1,jpower)
    need(mpower == 1584 and gpower == 2024, 'power-of-two countercontrol fixture')
    need(positive_clearing(2**mpower,jpower) == (mpower+gpower,ppower),
         'literal long-even-prefix countercontrol')

    # The obstruction is a general-state test, not a state on the canonical
    # path. It does not refute T or a controller using the full source history.
    summary = {
        'samples':len(records),
        'crossing_count':sum(z['crossing'] is not None for z in records),
        'crossing_and_d_remaining':sum(z['crossing'] is not None and
            z['crossing']['d'] > 0 for z in records),
        'negative_until_clearing':[z['r'] for z in records if z['crossing'] is None],
        'first_crossing_examples':[z for z in records if z['crossing'] is not None][:5],
        'max_remaining_fraction':max((Fraction(z['crossing']['d'],z['r']),z['r'])
            for z in records if z['crossing'] is not None),
        'fast_bound_slack':min((5*z['r']-2*(z['length']+z['closure']),z['r'])
            for z in records if z['r'] >= 60),
        'weaker_bound_max_scaled_defect':max((5*(z['length']+z['closure'])-14*z['r'],z['r'])
            for z in records),
        'resonance':{'H':H,'d':d0,'B':b0,'by_depth':by_depth},
        'guard_only_countercontrol':{'r':r,'j':j,'M':M,'t':t,'p':str(p),
             'minimum_total_length':t+j,'twice_slack':5*r-2*(t+j),
             'clearing_length':gfalse,'actual_total_length':t+gfalse,
             'terminal_numerator':pfalse,'actual_crossing':actual},
        'power_of_two_countercontrol':{'j':jpower,'M':mpower,
             'positive_tail':gpower,'total':mpower+gpower,'terminal_numerator':ppower},
    }
    need(summary['negative_until_clearing'] == list(range(1,7)), 'all six small crossing cases')
    need(summary['weaker_bound_max_scaled_defect'] == (56,1), 'exact finite weaker-bound maximum')
    need(summary['fast_bound_slack'] == (11,107), 'exact finite stronger-bound slack')
    need([z['r'] for z in records if z['r'] >= 60 and 4*z['closure'] > z['r']] == [65,71,111,131], 'auxiliary closure bound counterexamples')
    need(summary['weaker_bound_max_scaled_defect'][0] <= 60,
         'finite weaker-bound first test, r=1 through 1000 only')
    need(3**25 > 2**39, 'positive growth margin for weaker bound')
    summary['max_remaining_fraction'] = [str(summary['max_remaining_fraction'][0]),
                                       summary['max_remaining_fraction'][1]]
    (OUT/'normalization.json').write_text(json.dumps({'summary':summary,'records':records},indent=2)+'\n')
    print(json.dumps(summary))


if __name__ == '__main__':
    main()
