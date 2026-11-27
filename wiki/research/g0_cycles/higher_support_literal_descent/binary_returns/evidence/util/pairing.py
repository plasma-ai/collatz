"""Exact checks for packet pairing, its admission guard, and exceptional repair.

This is discovery evidence. It does not assert arbitrary ordinary source coverage.
"""
from itertools import combinations, product
from math import gcd
import json

from reach import HERE,ASSETS, F, aff, comp, data, check, parses


def primitive(w):
    return all(w != w[:d] * (len(w) // d)
               for d in range(1, len(w)) if len(w) % d == 0)


def numerator_cycle(w, D, N):
    z = N
    out = []
    for e in w:
        out.append(z)
        check((3*z+D) % 2**e == 0, 'integer common-denominator rows')
        z = (3*z+D) // 2**e
    check(z == N, 'complete numerator closure')
    return out


def main():
    u = (1, 2)
    v = (1, 2, 2)
    P = u*2 + v*2
    R = (u+v)*2
    T = F(499, 472), F(135, 472)
    for w, target in ((u, u), (P, R)):
        check(comp(T, aff(w)[-1]) == comp(aff(target)[-1], T), 'packet seam')
    z = F(148813, 6487)
    check(data(P)[2][0] == z and z > 8, 'source boundary floor')
    O = aff(P)[5]
    check(O == (F(243, 128), F(319, 128)), 'maximum observer')
    gaps = []
    for target in (R, u):
        rows = []
        for a, c in [comp(f, T) for f in aff(target)[:-1]]:
            A, C = O[0]-a, O[1]-c
            check(A > 0 and A*z+C > 0, 'global maximum bound')
            rows.append([str(A), str(C)])
        gaps.append(rows)
    # The 59-guard is exactly t != 0 mod 58, with t the total u count.
    check(2**10 % 59 == 3**6 % 59, 'v-squared multiplier')
    check(aff(v*2)[-1][1].numerator % 59 == 0, 'v-squared translation')
    check(8*pow(9, -1, 59) % 59 == 14, 'u multiplier inverse')
    check(pow(14, 58, 59) == 1 and
          all(pow(14, e, 59) != 1 for e in range(1, 58)), 'order 58')
    # Exhaustive finite grammar check; every accepted source and all its literal
    # target rows close, including arbitrarily positioned singleton-u packets.
    tested = 0
    for length in range(1, 9):
        for bits in product((0, 1), repeat=length):
            if 0 not in bits:
                continue
            w = sum((P if bit == 0 else u for bit in bits), ())
            target = sum((R if bit == 0 else u for bit in bits), ())
            D, N, xs = data(w)
            if D <= 0:
                continue
            Dt, Nt, ys = data(target)
            check(Dt == D and T[0]*xs[0]+T[1] == ys[0], 'whole fixed point')
            check(max(ys) < max(xs), 'strict maximum descent')
            forcing = xs[0].denominator
            native_x = forcing*xs[0]
            check(((forcing*ys[0]).denominator == 1) == ((native_x+5*forcing) % 59 == 0),
                  'exact phase admission')
            t = 2*bits.count(0)+bits.count(1)
            check((D % 59 == 0) == (t % 58 == 0), 'count guard')
            if D % 59:
                check(xs[0].denominator % ys[0].denominator == 0,
                      'conductor containment')
                # Explicit source-conditioned dyadic replacement, equal on x.
                h = (499*pow(D, -1, 59)) % 59 - 59
                check((499-h*D) % 59 == 0 and (135+h*N) % 59 == 0,
                      'dyadic replacement divisibility')
                That = F((499-h*D)//59, 8), F((135+h*N)//59, 8)
                check(That[0] > 0 and That[0]*xs[0]+That[1] == ys[0],
                      'dyadic replacement point')
                check(comp(That, aff(w)[-1]) == comp(aff(target)[-1], That),
                      'dyadic whole return')
                # Four nonzero weights on actual source phases beginning 121.
                # A cyclic source rotation can start at a P packet.
                a, b = That
                choices = []
                for d in range(1, 5):
                    coeff = ((3-a-3*b+3*d)/2,
                             (5*a-b-5)/2-d,
                             2*(b-a+1)-F(3, 2)*d,
                             F(d))
                    if all(coeff):
                        choices.append(coeff)
                        check(sum(coeff) == 1 and
                              tuple(sum(c*f[j] for c, f in zip(coeff, aff((1,2,1))))
                                    for j in (0,1)) == That,
                              'four-phase mass-one law')
                check(choices, 'nonzero choice')
            tested += 1

    fixtures = []
    for m0,n0 in ((2,1),(8,7),(21,15)):
        fw, fv = P*m0+u*n0, R*m0+u*n0
        fd, fn, fx = data(fw)
        td, tn, fy = data(fv)
        check(fd > 0 and primitive(fw) and max(fy) < max(fx), 'large primitive fixture')
        check(fx[0].denominator % fy[0].denominator == 0, 'large fixture admission')
        if (m0,n0) == (8,7):
            check(1688 < min(fx) < 1689 and gcd(len(fw),sum(fw)) == 1,
                  'large coprime minimum fixture')
        fixtures.append(dict(m=m0,n=n0,K=len(fw),A=sum(fw),count_gcd=gcd(len(fw),sum(fw)),
                             minimum=str(min(fx)),source_max=str(max(fx)),target_max=str(max(fy)),
                             conductor=str(fx[0].denominator)))

    # Counterexample to removing the conductor guard: a native source whose
    # full rewrite gains a 59 in its conductor, although its height decreases.
    m, n = 21, 16
    w = P*m + u*n
    target = R*m + u*n
    D, N, xs = data(w)
    Dt, Nt, ys = data(target)
    check(primitive(w) and gcd(D, N) == 59 and gcd(D, Nt) == 1,
          'exceptional primitive conductor fixture')
    check(D % (59*59) != 0 and max(ys) < max(xs), 'exceptional valuation/rank')
    q = D//59
    check(all((q*x).denominator == 1 for x in xs), 'native integral source')
    menu = []
    for order in ('uuvv','uvuv','uvvu','vuuv','vuvu','vvuu'):
        block = sum((u if c == 'u' else v for c in order), ())
        zz = data(block)[2][0]
        alpha = (zz+5)/(z+5)
        chart = alpha, 5*(alpha-1)
        check(comp(chart,aff(P)[-1]) == comp(aff(block)[-1],chart), 'menu P seam')
        check(comp(chart,aff(u)[-1]) == comp(aff(u)[-1],chart), 'menu u seam')
        dc, nc, vals = data(block*m+u*n)
        admitted = q % vals[0].denominator == 0
        descent = max(vals) < max(xs)
        check(not(admitted and descent), 'six-choice exceptional obstruction')
        menu.append(dict(order=order, chart=list(map(str,chart)), admitted=admitted,
                         strict_maximum_descent=descent))

    # Repair the exceptional source by coordinating several actual P rewrites.
    # Changing one packet changes the full carry by this exact integer amount.
    delta = data(R)[1]-data(P)[1]
    increments = [delta * 2**(16*i) * 3**(10*(m-1-i)+2*n)
                  for i in range(m)]
    base_vals = numerator_cycle(w, D, N)
    repairs = []
    admitted_failure = None
    checked = []
    for support in range(1, 5):
        congruent = ranked = 0
        for chosen in combinations(range(m), support):
            Ny = N+sum(increments[i] for i in chosen)
            if Ny % 59:
                continue
            congruent += 1
            ww = sum((R if i in chosen else P for i in range(m)), ()) + u*n
            vals = numerator_cycle(ww, D, Ny)
            check(primitive(ww), 'admitted subset keeps the original primitive period')
            check(all(z > 0 and z % 59 == 0 and (z//59) % 2 for z in vals),
                  'positive odd native target for every admitted subset')
            if max(vals) >= max(base_vals):
                if admitted_failure is None:
                    admitted_failure = dict(chosen=list(chosen),carry=str(Ny),
                                            source_max=str(max(base_vals)//59),
                                            target_max=str(max(vals)//59))
                continue
            ranked += 1
            if len(repairs) < 3:
                check(data(ww)[1] == Ny, 'independent changed-carry check')
                check(all(z % 59 == 0 for z in vals), 'native target admission')
                check(all((z//59) % 2 for z in vals), 'native odd target')
                repairs.append(dict(chosen=list(chosen), word=''.join(map(str,ww)),
                                    carry=str(Ny), conductor=str(F(Ny,D).denominator),
                                    primitive=primitive(ww),
                                    source_max=str(max(base_vals)//59),
                                    target_max=str(max(vals)//59)))
        checked.append(dict(support=support, congruent=congruent, ranked=ranked))
        if repairs:
            break
    controls = json.loads((ASSETS/'controls.json').read_text())
    controls_out = [dict(name=c['name'], covered=parses(tuple(c['word']), (P,u)))
                    for c in controls]
    check(T[0]*5-T[1] == 5 and T[0]*(-5)+T[1] == -5,
          'signed u controls are fixed, not lowered')
    defects5 = []
    for sw, tv in ((u,u),(P,R)):
        l,r = comp(T,aff(sw,5)[-1]),comp(aff(tv,5)[-1],T)
        defects5.append([str(l[i]-r[i]) for i in (0,1)])
    out = dict(P=P,R=R,u=u,T=list(map(str,T)),boundary_floor=str(z),gaps=gaps,
               tested=tested,fixtures=fixtures,controls=controls_out,multiplier5_defects=defects5,
               exception=dict(m=m,n=n,K=len(w),A=sum(w),D=str(D),N=str(N),Nt=str(Nt),
                              source_conductor=str(q),target_conductor=str(D),menu=menu),
               repair_counts=checked,repairs=repairs,admitted_failure=admitted_failure)
    (HERE/'pairing.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(tested=tested,controls=controls_out,repair_counts=checked,
                          admitted_failure=admitted_failure,
                          repairs=repairs,multiplier5_defects=defects5),indent=2))


if __name__ == '__main__':
    main()
