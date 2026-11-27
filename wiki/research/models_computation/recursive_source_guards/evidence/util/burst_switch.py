"""Replay original-rank burst switches and their unresolved complementary guards."""

from fractions import Fraction as F

from .guard_returns import affine, load, rank, replay, step, v2
from .reentry_guards import orbit


def run(check):
    data = load('burst_switch.json')
    prefix = 'OOE'*12+'EOEO'
    check(len(prefix) == 40 and prefix.count('O') == 26,
          'literal forty-letter stalled-burst prefix')
    check(2**40-3**25 > 59 and 3**31 > 2**47 and
          9*3**26 > 30*2**36, 'strict coefficients in the original-rank proof')

    calibration = data['initial_boundary']
    n,p = calibration['n'],calibration['p']
    zs,ps = orbit(n,44),orbit(p,3)
    check(calibration == {'n':8177617731579,'K':119,'k':2,'p':9452563549097,
                          'source_clock':44,'companion_clock':3,
                          'meeting':10634133992735,'first_rank_drop':42}
          and zs[-1] == ps[-1] == calibration['meeting'] and p == (zs[40]-1)//2
          and rank(p)<rank(n), 'original numerical loss has the stated later merger')
    check(all(rank(z)>=rank(n) for z in zs[:42]) and rank(zs[42])<rank(n),
          'that small-height calibration pays before its merger and is not new early coverage')

    for row in load('switching_guards.json')['prime_shadow']:
        n,m,L = row['n'],row['m'],row['L']
        b = row['first_odd_boundary']
        g,a,z = b['g'],b['a'],b['Z']
        clock = L+1+min(g,a)
        value = orbit(m,clock)[-1]
        check(orbit(n,L+g)[-1] == z and value >= z,
              'first boundary allows a dominating even companion checkpoint')
        if a >= g:
            check(value == 2**(a-g)*b['X'] and
                  11*value == 3**(L//12+1)*z+(b['carry'] >> g),
                  'exact frozen-even repair without changing the original companion')

    for row in data['pointwise_failures']:
        K,n,m = row['K'],row['n'],row['m']
        check(K == 20183 and n == 2**36*K-5 and m == (2*n-9)//11,
              'fixed positive pointwise-domination counterexample')
        xs = orbit(m,row['companion_first_one']+2)
        zs = orbit(n,row['first_rank_drop'])
        t = row['source_clock']
        check(xs.index(1) == row['companion_first_one'] == 289 and xs[-3:] == [1,2,1],
              'complete companion orbit enters its native terminal cycle')
        check(max(xs) == row['companion_peak'] and
              xs.index(max(xs)) == row['companion_peak_clock'] == 35,
              'maximum over every past and future companion clock')
        check(zs[t] == row['source_value'] > max(xs) and zs[t] % 2 == 1,
              'unpaid odd source exceeds the complete companion orbit')
        check(all(rank(z) >= rank(n) for z in zs[:-1]) and rank(zs[-1]) < rank(n),
              'first original-rank payment is clock ninety-one')

    check([r['j'] for r in data['long_losses']] == [1,2,4,10,20],
          'declared finite long-loss panel')
    check(affine('OEEEEO') == (F(9,64),F(35,64)),
          'positive rational shadow has its literal affine return')
    for row in data['long_losses']:
        j,k,K,n,m,v = (row[key] for key in ('j','k','K','n','m','v'))
        check(k == 6*j and K % 1056 == 119 and n == 2**36*K-5 and
              m == (2*n-9)//11 and 3**26*K-15 == 2**(k+4)*v,
              'one positive original and its actual prime companion throughout the delay')
        sw,cw = prefix+'O'*k+'E', 'OOOE'*9+'O'+'E'*4+'OEEEEO'*j+'E'
        check((sw,cw) == (row['source_word'],row['companion_word']),
              'declared source and companion forced words')
        zs,xs = replay(n,sw,check),replay(m,cw,check)
        z0,x0 = zs[40],xs[41]
        check(z0 == row['source_start'] == 2**k*v-1 and
              x0 == row['companion_start'] and 11*x0 == 9*z0+16,
              'exact successor of eighty-eight X equals eighty-one Z plus one-ninety-one')
        check(88*xs[41] == 81*zs[37]+191 and v % 4 == 3 and
              v % 3 == 0 and v % 9 != 0, 'binary and ternary guards of the long-loss subfamily')
        check(xs[41+k] == (3**(2*j+2)*v+7)//11 and
              max(xs[41:42+k]) == row['max_companion_during_shadow'] == step(x0),
              'complete forced contraction interval has its first odd-step maximum')
        check(zs[41] == row['next_source_odd'] > max(xs[41:42+k]),
              'source already outruns every companion clock in the forced interval')
        s,x,q = zs[-1],xs[-1],4*j-2
        check((len(sw),len(cw)) == (row['source_clock'],row['companion_clock']) and
              s == row['source_end'] and x == row['companion_end'] and q == row['q'] and
              s == 11*3**q*x-(7*3**q+1)//2 and s % 3 == x % 3 == 1,
              'odd endpoints of the complementary long delay with both original clocks')
        check(rank(n) == row['R'] and rank(s) == row['source_rank'] and
              all(rank(z) >= rank(n) for z in zs), 'long-delay source never paid its original rank')
        rp = row['replacement']
        p = (z0-1)//2
        ps = replay(p,'O'*(k-1),check)
        check(p == rp['p'] and rank(p) == rp['rank'] == (3**25*K-5)//16 and
              rank(m) == rp['old_companion_rank'] < rank(p) < rank(n),
              'replacement is original-rank eligible but is not a strict decrease from the old companion')
        for h in range(k-2):
            check(8*(ps[h+2]+1) == 9*(zs[40+h]+1) and ps[h+2] > zs[40+h],
                  'eligible replacement covers the interior of the delay at its actual clocks')
        source = orbit(n,rp['first_forward_drop'])
        companion = orbit(p,rp['first_one']+2)
        check(all(rank(z) >= rank(n) for z in source[:-1]) and rank(source[-1]) < rank(n),
              'exact first rank drop for the replacement test')
        check(companion.index(1) == rp['first_one'] and companion[-3:] == [1,2,1],
              'complete replacement orbit for a finite early-merger comparison')
        times = {}
        for t,z in enumerate(companion):
            times.setdefault(z,t)
        meeting = next(({'source_clock':t,'companion_clock':times[z],'value':z}
                        for t,z in enumerate(source[:-1]) if z in times),None)
        check(meeting == rp['meeting_before_drop'], 'first literal merger before ordinary payment')
        if j == 1:
            check(s % 4 == 3 and rank((s-1)//2) == rank(s)//2 > rank(n),
                  'a fresh half-height reset at the later source violates the original threshold')

    check(len(data['paying_family']) == 18 and
          sorted({r['k'] for r in data['paying_family']}) == [6,7,12,18,60,120],
          'declared positive inputs for the infinite literal-merger family')
    for row in data['paying_family']:
        k,K,n,p,v,q = (row[key] for key in ('k','K','n','p','v','q'))
        check(k >= 6 and K % 3 == 2 and v > 0 and v % 2 and
              3**26*K-15 == 2**(k+4)*v and q == 3**(k-1)*v and q % 8 == 7,
              'literal hypotheses of the stalled-burst companion theorem')
        check(n == 2**36*K-5 and p == 2**(k-1)*v-1 and
              rank(n) == row['R'] and rank(p) == row['companion_rank'] == (3**25*K-5)//16
              and rank(p)<rank(n), 'original-rank guard for the new literal companion')
        sw,cw = prefix+'O'*k+'EE','O'*(k-1)+'EO'
        zs,ps = replay(n,sw,check),replay(p,cw,check)
        check((len(sw),len(cw)) == (row['source_clock'],row['companion_clock']) == (k+42,k+1)
              and zs[-1] == ps[-1] == row['meeting'] == (3*q-1)//4,
              'actual unequal-time merger with the original source')
        check(all(rank(z)>=rank(n) for z in zs), 'literal merger precedes every forward rank payment')

    check([r['e'] for r in data['scaled_successors']] == list(range(2,9)),
          'both parities and several valuations in the complementary gap panel')
    for row in data['scaled_successors']:
        e,k,K,n,p,q = (row[key] for key in ('e','k','K','n','p','q'))
        zs,ps = orbit(n,row['source_clock']+1),orbit(p,row['companion_clock']+1)
        check(n == 2**36*K-5 and K % 1056 == 119 and
              v2(q-1) == e and zs[40+k] == 3*q-1 and ps[k-1] == q-1,
              'scaled pair consists of actual values of the original and its replacement')
        sw = 'EO'*(e//2)+('EE' if e % 2 else 'O')
        s,c = replay(3*q-1,sw,check)[-1],replay(q-1,'E'*e+'O',check)[-1]
        a,offset = (e//2,1) if e % 2 else (e//2+1,7)
        check((a,offset,s,c) == (row['a'],row['offset'],row['source'],row['companion'])
              and 2*s-offset == 3**a*(2*c-1), 'exact complete first complementary gap map')
        check(zs[-2] == s and ps[-2] == c and
              (row['source_clock'],row['companion_clock']) == (41+k+e,k+e),
              'complementary gap advances both original clocks without a reset')
        check(rank(p)<rank(n) and all(rank(z)>=rank(n) for z in zs),
              'complementary examples stay unpaid through the next transition')
    row = next(r for r in data['scaled_successors'] if r['e']==7)
    failure = data['carry_alphabet_failure']
    s,c = step(row['source']),step(row['companion'])
    check(row['companion'] % 2 == 0 and row['source'] % 2 == 1 and
          failure == {'K':row['K'],'before':[3,1],'after':[4,43],'source':s,'companion':c}
          and 2*s-43 == 3**4*(2*c-1), 'an actual unpaid successor leaves the two-carry alphabet')

    row = data['complement_merger']
    sw,cw = row['source_tail'],row['companion_tail']
    aa,bb = affine(sw)
    a,b = affine(cw)
    residue,modulus = row['residue'],row['modulus']
    check(len(sw) == len(cw) == row['clock'] == 147 and
          [sw.count('O'),cw.count('O')] == row['odd_counts'] == [74,75]
          and modulus == 2**147 and 0<residue<modulus and residue % 4 == 1,
          'declared genuine complementary binary guard')
    check(3*aa == a and bb-aa == b-a and
          row['affine'] == [int(a*modulus),int((b-a)*modulus),modulus],
          'symbolic affine equality of the scaled pair, independent of the witness')
    for lift in (0,1,3):
        q = residue+modulus*lift
        check(replay(3*q-1,sw,check)[-1] == replay(q-1,cw,check)[-1],
              'literal native parity cylinders on the retained terminal guard')
    witness = data['long_losses'][-1]
    check(row['original'] == witness['n'] and row['replacement'] == witness['replacement']['p']
          and row['meeting'] == witness['replacement']['meeting_before_drop'],
          'complement terminal keeps the same original rank and replacement clocks')

    row = data['r4_normalized']
    n,p,p0 = row['n'],row['odd_part'],row['even_candidate']
    zs,xs = orbit(n,77),orbit(p,134)
    check(n == 2**48*71-5 and zs[49] == row['source_checkpoint'] and
          p0 == (zs[49]-1)//2 and p == p0//16 and v2(p0) == row['discarded_even_prefix'] == 4,
          'second retained loss normalizes the even companion to its actual odd part')
    check(rank(p) == row['companion_rank'] < rank(n) == row['R'] and
          2**51-3**32 > 33, 'uniform original-rank bound for the normalized companion')
    q,e = row['q'],row['e']
    post = row['post_gap']
    check(q == (zs[49]+1)//2 and e == v2(q-1) == 4 and
          post == {'source_clock':55,'companion_clock':1,'source':zs[55],
                   'companion':xs[1],'a':3,'carry':7}
          and 2*zs[55]-7 == 3**3*(2*xs[1]-1),
          'normalized companion reaches the same exact scaled-pair language at clock one')
    check(row['source_clock'] == 49 and row['source_height'] == 1 and
          xs.index(1) == row['first_companion_one'] == 132 and xs[-3:] == [1,2,1]
          and row['first_source_rank_drop'] == 77 and
          all(rank(z)>=rank(n) for z in zs[:-1]) and rank(zs[-1])<rank(n),
          'complete second companion orbit and first original source payment')
    check(row['meeting_before_drop'] is None and not set(zs[:-1]).intersection(xs),
          'no clock of the second companion gives a merger before ordinary source payment')
    print('eligible burst-switch family; contracting shadow; complete first scaled-gap maps')
