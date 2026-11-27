"""Paid quotients, complete-bank height and macro-centre denominators.

Only exact integers/Fractions decide assertions. Logarithms display charged
heights. Original power parameters and the seven periodic guards are fixed.
No source census, new minimization, factorization oracle or theorem on arity.
"""

from util.checking import need
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import math

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
BASE = ROOT / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns'


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


a = module('bank_shared', HERE/'divided_cuts.py')
cu = module('cuts_press', BASE/'power_separation/joint_residue_transfer/evidence/util/cuts.py')




def vp(x, p):
    x = abs(x)
    need(x != 0, 'nonzero valuation')
    n = 0
    while x % p == 0:
        x //= p
        n += 1
    return n


def core(x, primes=(2, 3)):
    x = abs(x)
    need(x != 0, 'nonzero core')
    for p in primes:
        while x % p == 0:
            x //= p
    return x


def logq(x):
    x = F(x)
    return math.log2(abs(x.numerator))-math.log2(x.denominator)


def complete_bank(w):
    """The entire non-source bank with the terminal centre fixed at 81."""
    T, O, E = a.data(w)
    B = 22*E - 7*3**O + 88*2**T
    pairs = []
    s = b = 0
    for d, n in a.runs(w):
        if d == 3:
            D = 27**n - 16**n
            V = -72*2**s*3**(O-b-3*n)*D
            need(vp(D, 11) == 1+vp(n, 11), 'run LTE')
            pairs.append(V)
        s += (d+1)*n
        b += d*n
    need(B == 81*3**O+sum(pairs), 'full original-power bank')
    need(B % 2 == 1 and B % 11 != 0, 'aggregate bank is a two/eleven unit')
    need(B % 11 == 81*pow(3, O, 11) % 11, 'no accumulated eleven cancellation')
    need(9*3**O+72*2**T <= B <= 81*3**O, 'uniform real interval')
    trailing = a.runs(w)[-1][1] if w and w[-1] == 2 else 0
    ell = 2*trailing
    if pairs:
        need(vp(B, 3) == ell+2, 'last three-run fixes the three valuation')
        K = B//3**(ell+2)
        need(core(K, (2,3,11)) == K, 'fully merged coefficient prime to 66')
        need(3**(O-ell) < K <= 9*3**(O-ell), 'merged core restores odd span')
    else:
        K = 1
        need(B == 81*3**O, 'all-two bank')
    negative_core = core(sum(pairs), (2,3,11)) if pairs else 1
    return dict(T=T, O=O, ell=ell, three_runs=len(pairs),
                bank=str(B), bank_core=str(K), bank_core_bits=logq(K),
                bank_core_excess_over_three_span=(logq(K)-(O-ell)*math.log2(3) if pairs else None),
                individual_pair_charge_bits=sum(logq(core(v,(2,3,11))) for v in pairs),
                negative_bank_merged_charge_bits=logq(negative_core),
                v11_full_bank=0)


def negative_group_spans(w):
    """Every contiguous reduced group pays its full internal ternary span.

    At S={2,3,11}, the only possible refund is its explicitly retained v11.
    """
    T,O,_=a.data(w)
    s=b=0
    pp=[]
    for d,n in a.runs(w):
        if d==3:
            pp.append((s,b,n,72*2**s*3**(O-b-3*n)*(27**n-16**n)))
        s+=(d+1)*n
        b+=d*n
    rows=[]
    for i in range(len(pp)):
        total=0
        for j in range(i,len(pp)):
            total+=pp[j][3]
            vtwo=pp[i][0]+3
            vthree=O-pp[j][1]-3*pp[j][2]+2
            C=total//(2**vtwo*3**vthree)
            B=pp[j][1]+3*pp[j][2]-pp[i][1]
            need(vp(total,2)==vtwo and vp(total,3)==vthree,'ordered positive group extremes')
            need(core(C)==C,'group core prime to six')
            need(27*C>=11*3**B and 115*C<243*3**B,'uniform span price')
            rows.append(dict(first=i,last=j,odd_span=B,core=str(C),
                             core_bits=logq(C),v11=vp(C,11),
                             outside_2_3_11_bits=logq(core(C,(2,3,11)))))
    return rows


def y_centre(w, p=3, sign=1):
    T, O, E = a.data(w, p)
    # data() uses +2^d; sign -1 reverses the translation.
    Q = p**O-2**T
    need(Q > 0, 'expanding word')
    return 22*F(sign*E,Q)-7


def macro_segments(w):
    """Initial twos, then whole three-runs followed by the next two-run."""
    rr = a.runs(w)
    out = []
    i = 0
    if rr and rr[0][0] == 2:
        out.append([2]*rr[0][1])
        i = 1
    while i < len(rr):
        need(rr[i][0] == 3, 'macro starts with three')
        word = [3]*rr[i][1]
        i += 1
        if i < len(rr):
            need(rr[i][0] == 2, 'macro two suffix')
            word += [2]*rr[i][1]
            i += 1
        out.append(word)
    # Coalesce repetitions of the same macro; its centre is unchanged.
    grouped = []
    for seg in out:
        if grouped and grouped[-1][0] == seg:
            grouped[-1][1] += 1
        else:
            grouped.append([seg,1])
    need([d for seg,r in grouped for _ in range(r) for d in seg] == list(w), 'same literal macro word')
    return grouped


def macro_bank(w, source_coefficient=F(7), source_offset=F(0)):
    if not w:
        return None
    groups = macro_segments(w)
    centres = [y_centre(seg) for seg,r in groups]
    rational_coeffs = [F(source_coefficient),F(source_offset)+centres[0]]
    rational_coeffs += [d-c for c,d in zip(centres,centres[1:])]
    M = math.lcm(*(c.denominator for c in rational_coeffs))
    T, O, E = a.data(w)
    coeffs = [int(M*c) for c in rational_coeffs]
    bank = coeffs[1]*3**O
    t = o = 0
    transitions = []
    for i, (seg, r) in enumerate(groups[:-1]):
        tt, oo, _ = a.data(seg)
        t += r*tt
        o += r*oo
        c = M*(centres[i+1]-centres[i])
        need(c.denominator == 1, 'global denominator clearing')
        need(coeffs[i+2]==c.numerator,'rational macro coefficient list')
        bank += c.numerator*2**t*3**(O-o)
        transitions.append(str(c))
    expected = M*(22*E+(source_offset-7)*3**O+(7+centres[-1])*2**T)
    need(expected.denominator == 1 and bank == expected, 'macro bank retains exact original power')
    nonzero = [c for c in coeffs if c]
    cg=math.gcd(*nonzero)
    outside_g=core(cg,(2,3,11))
    return dict(macros=[dict(word=''.join(map(str,s)),repeat=r,centre=str(c))
                       for (s,r),c in zip(groups,centres)],
                common_denominator=str(M),coefficients=[str(c) if abs(c).bit_length()<12000 else f'integer of {abs(c).bit_length()} bits; reconstructed from the fixed input U' for c in coeffs],
                coefficient_charge_2_3_bits=sum(logq(core(c)) for c in nonzero),
                coefficient_charge_2_3_11_bits=sum(logq(core(c,(2,3,11))) for c in nonzero),
                common_outside_2_3_11_factor=str(outside_g),
                primitive_coefficient_charge_2_3_11_bits=sum(logq(core(c,(2,3,11))) for c in nonzero)-len(nonzero)*logq(outside_g),
                denominator_bits=logq(M),raw_dimension=len(nonzero))


def endpoint_mod(N, w, modulus):
    y = 7*pow(3,N,modulus)%modulus
    for d in w:
        y = (3**d*y+(81 if d==2 else 99))*pow(2**(d+1),-1,modulus)%modulus
    return y


def macro_coordinates(z, w):
    """s=3(z+4)/4, with actual integers at every retained cut."""
    s = F(3*(z+4),4)
    need(s.denominator == 1, 'initial s integer')
    s = s.numerator
    rows = []
    for d in w:
        need(a.v2(z)==d, 'literal macro-coordinate depth')
        znew,rem=divmod(3**d*z+2**d,2**(d+1))
        need(rem==0 and a.v2(znew) in (2,3), 'accepted integer endpoint')
        sn=F(9*s,8) if d==2 else F(27*(s-1),16)
        need(sn.denominator==1 and sn==F(3*(znew+4),4), 'exact macro-coordinate recurrence')
        s=sn.numerator
        z=znew
        need(z%3==2, 'all post-block endpoints are three units')
        rows.append(dict(d=d,v2_z=a.v2(z),v3_z=vp(z,3),v3_s=vp(s,3),
                         height_z_bits=logq(z),outside_2_3_height_bits=logq(core(z))))
    return rows


def quotient_tests():
    out=[]
    for n in (1,2,3,4,5,11,22):
        U,V=27**n,16**n
        D=U-V
        # A=-U*t, B=V*t spans the saturated integer kernel of V*A+U*B.
        need(math.gcd(U,V)==1, 'saturated primitive line')
        need(math.gcd(D,V)==1, 'quotient map primitive at every finite place')
        # Restricted sum is -D*t; at 11 its valuation is v11(D)+v11(t),
        # and at infinity it is |D*t|. Both costs survive coordinate change.
        out.append(dict(n=n,kernel_generator=[-U,V],sum_coefficient=-D,
                        v11_sum_coefficient=vp(D,11),
                        outside_2_3_11_core=str(core(D,(2,3,11))),
                        archimedean_form_height_bits=logq(D)))
    return out


def adjacent_centres():
    out=[]
    for p in (1,2,3,4,8):
        Q=27*9**p-16*8**p
        R=27*9**(p+1)-16*8**(p+1)
        c=y_centre([3]+[2]*p)
        d=y_centre([3]+[2]*(p+1))
        need(d-c==F(2**(3*p+7)*3**(2*p+2)*11,Q*R),'adjacent macro-centre determinant')
        out.append(dict(p=p,Q=str(Q),Q_next=str(R),centre=str(c),
                        difference=str(d-c),cleared_difference=str((d-c)*Q*R),
                        denominator_bits=logq(Q*R)))
    return out


def generic_price_controls():
    """Refute only the indicated shape-blind prices, not the literal P5 input.

    The variable-prime test even uses the same D_n=27^n-16^n and an exact
    original three-power. It lacks the actual P5 bank and source/bank gap.
    No factorization of D_n is needed: if r distinct primes divide an
    integer D, then r! <= D. The factorial bound is an upper bound on r.
    """
    n=10000
    X=27**n
    D=X-16**n
    Y=-D
    need(X+Y==16**n,'run-core moving-prime counterfamily')
    fac=1
    rmax=1
    while fac*(rmax+1)<=D:
        rmax+=1
        fac*=rmax
    need(fac<=D<fac*(rmax+1),'factorial prime-count upper bound')
    # 3^5<2^8 proves (1/10)log2(X)<12n/25, without rounding.
    margin=F(4*n)-F(12*n,25)-5*(rmax+2)
    need(margin>0,'five-bit variable-prime price is contradicted')
    m=100
    bank=sum(8**j*9**(m-1-j) for j in range(m))
    need(9**m-bank==8**m,'fixed-S geometric identity')
    # With epsilon=1/10 and 5/2 per bank coordinate, the excess is linear.
    # Again use log2(3)<8/5 to make the lower bound exact.
    excess=F(3*m)-F(8*m,25)-F(5*m,2)
    need(excess>0,'generic two-and-a-half-bit coordinate price is contradicted')
    return dict(variable_primes=dict(n=n,dyadic_precision=4*n,
                distinct_prime_upper_bound=rmax,place_count_upper_bound=rmax+2,
                epsilon='1/10',price_per_place=5,
                precision_excess_lower_bound=str(margin),
                scope='nonliteral run-core equation; real source/bank dominance of Z is absent'),
                fixed_primes=dict(m=m,dyadic_precision=3*m,bank_coordinates=m,
                epsilon='1/10',price_per_coordinate='5/2',
                precision_excess_lower_bound=str(excess),
                scope='ordered geometric S-unit bank; not the actual P5 coefficients or source/bank gap'))


def main():
    out=dict(quotients=quotient_tests(),adjacent_macro_centres=adjacent_centres(),
             generic_price_controls=generic_price_controls(),powers=[],periodic=[],nonpowers=[])
    for N in (122420,5334230,1215047510):
        dep,ys,exitd=a.word_from_res(a.zres(N,480),480)
        w=dep[:-1]
        cuts=[]
        for j in range(1,len(w)+1):
            pre=w[:j]
            rec=complete_bank(pre)
            T,O,_=a.data(pre)
            q=T+a.v2res(22*ys[j-1][0]+88,ys[j-1][1])
            mod=1<<480
            need(a.v2res((7*pow(3,N+O,mod)+int(rec['bank']))%mod,480)==q,'original power at every cut')
            # At 11 the full-source sum can gain; its bank alone never does.
            yy=endpoint_mod(N,pre,11**8)
            sum11=vp((yy+81)%(11**8),11) if (yy+81)%(11**8) else 8
            rec.update(cut=j,full_sum_v2=q,full_sum_v11=sum11)
            mc=macro_bank(pre)
            rec.update(macro_dimension=mc['raw_dimension'],macro_charge_bits=mc['primitive_coefficient_charge_2_3_11_bits'])
            cuts.append(rec)
        out['powers'].append(dict(N=N,word=''.join(map(str,w)),exit_depth=exitd,
                                   cuts=cuts,macro_bank=macro_bank(w),negative_groups=negative_group_spans(w)))
    fixtures=[('23',58,68),('23',59,76),('223',151,268),('223',149,352),
              ('223',213,940),('233',33,2512),('233',37,2044)]
    for u,n,C in fixtures:
        guard,z=cu.periodic_fixture(tuple(map(int,u)),n,C)
        w=list(map(int,guard['future_word']))
        Q,E,o=guard['Q'],guard['E_u'],guard['o']
        need(Q*z==C*3**(n*o)-E,'same original periodic endpoint')
        y=22*z+7
        cuts=[]
        for j,d in enumerate(w,1):
            need(a.v2(z)==d,'literal periodic depth')
            z=(3**d*z+2**d)//2**(d+1)
            need(a.v2(z) in (2,3),'accepted periodic guard')
            rec=complete_bank(w[:j])
            T,O,Fw=a.data(w[:j])
            # Periodic source replaces 7*3^N-7 by (22C3^(no)-22E)/Q.
            K=Q*(22*Fw+88*2**T)-22*E*3**O
            need(22*C*3**(n*o+O)+K==Q*2**T*(22*z+88),'fixed periodic power bank')
            cuts.append(dict(T=T,O=O,periodic_bank_v11=vp(K,11),
                             periodic_source_v11=vp(22*C,11),bank_core_bits=logq(core(K))))
        out['periodic'].append(dict(period=u,n=n,C=C,guard=guard,cuts=cuts,
                                    macro_bank=macro_bank(w,F(22*C,Q),F(7)-F(22*E,Q))))
    for label in ('weak_fake','strong_fake'):
        row=json.loads((BASE/f'terminal_bank/evidence/assets/{label}.json').read_text())
        U=int(row['U_hex'],16)
        w=list(map(int,row['word'][:128]))
        z=7*(U-1)//22
        need(22*z==7*(U-1),'ordinary nonpower source')
        rows=macro_coordinates(z,w)
        for j in range(1,len(w)+1):
            complete_bank(w[:j])
        out['nonpowers'].append(dict(label=label,scope='first 128 literal blocks',
                                    source_charge_bits=logq(core(7*U)),
                                    bank=complete_bank(w),macro_bank=macro_bank(w,F(7*U)),
                                    negative_group_count=len(negative_group_spans(w)),
                                    first_endpoint=rows[0],last_endpoint=rows[-1]))
    # Native signed cycle: the relevant centre form is literally zero.
    z=4
    need((9*z-4)//8==z and F(z)+F(-4)==0,'signed centre form vanishes')
    out['signed_control']=dict(z=z,depth=2,centre=-4,centre_form=0)
    # Native five-map: perform the complete fixed ordinary prefix and every
    # macro-centre identity. It has positive affine expansion as well.
    z=14743768
    qw=[3,3,2,2,2,3]
    qrows=[]
    for d in qw:
        need(a.v2(z)==d,'quinary literal depth')
        znew,rem=divmod(5**d*z+2**d,2**(d+1))
        need(rem==0,'quinary integer division')
        need(F(znew)+F(2**d,5**d-2**(d+1))==F(5**d,2**(d+1))*(z+F(2**d,5**d-2**(d+1))), 'quinary centre')
        z=znew
        qrows.append(dict(d=d,z=z))
    need(z==214550063188,'quinary original endpoint')
    out['quinary_control']=dict(source=14743768,word='332223',cuts=qrows,
                                centres=[str(y_centre(seg,5)) for seg,r in macro_segments(qw)],
                                commutator_translation='75/32',ternary_commutator_translation='9/32')
    return out
