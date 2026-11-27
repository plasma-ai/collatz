"""Exact finite base for all R_a^h R_b^k, a=11,12,13 and b>=14.

The infinite tail is explicitly conditional on L328's published Rhin input.
This program checks its elementary tail comparisons and two independent
finite-base routes: integer affine composition and rational log intervals.
No floating point and no cached pass flags enter a conclusion.
"""


def run():
    from fractions import Fraction as F


    from .support import require

    def log_interval(z, terms=40):
        lower = 2*sum((z**(2*j+1)/F(2*j+1) for j in range(terms)),F(0))
        tail = 2*z**(2*terms+1)/((2*terms+1)*(1-z*z))
        return lower,lower+tail

    l2,u2 = log_interval(F(1,3))
    l3,u3 = log_interval(F(1,2))
    require(l2>F(9,13) and u2<F(7,10) and l3-u2>F(2,5),
            'elementary logarithm constants')
    require(2*F(2**21-3**13,2**21+3**13)>F(1,4),
            'A_13 > 1/4 from the elementary log lower bound')
    require(3**5<2**8, 'log2(3)<8/5')
    require(2**(10*1024+750)>520**50*(27*1024)**665,
            'k>=2 infinite-tail base inequality')
    require(1025**665<2**10*1024**665,
            'k>=2 infinite-tail monotonicity')
    require(2**(10*256-10)>520**10*(27*256)**133,
            'k=1 infinite-tail base inequality')
    require(257**133<2**10*256**133,
            'k=1 infinite-tail monotonicity')

    count = 0
    max_h = max_T = 0
    worst = None
    smallest_log_margin = None
    for a in (11,12,13):
        pa,qa = 3**a,2**(a+8)
        da = qa-pa
        Alo,Ahi = (a+8)*l2-a*u3,(a+8)*u2-a*l3
        require(Alo>F(1,4), 'all contracting logarithms')
        for k in range(1,74):
            maxb = 255 if k==1 else 1023//k
            for b in range(14,maxb+1):
                pb,qb = 3**b,2**(b+8)
                n = b*k
                pbk,qbk = pb**k,qb**k
                # Exact monotone search for the least h>=1 making D positive.
                lo,hi = 0,2*n
                require(qa**hi*qbk>pa**hi*pbk, 'finite h bracket')
                while hi-lo>1:
                    mid = (lo+hi)//2
                    if qa**mid*qbk>pa**mid*pbk:
                        hi = mid
                    else:
                        lo = mid
                h = hi
                pah,qah = pa**h,qa**h
                T,E = a*h+b*k,(a+8)*h+(b+8)*k
                D = qah*qbk-pah*pbk
                require(D>0,'positive closing base')
                # Compose the two geometric sums with integer arithmetic.
                NA = qa*((qah-pah)//da)//8
                NB = qb*((qbk-pbk)//(qb-pb))//8
                N = pbk*NA+NB*qah
                wnum,wden = pah*N+NA*D,qah*D
                require(0<wnum<2**(b+5)*wden,
                        'the end of the contracting run is below its ordinary floor')
                ratio = F(wnum,2**(b+5)*wden)
                if worst is None or ratio>worst[0]:
                    worst = (ratio,a,b,h,k,F(wnum,wden))

                # Separate route: log interval determines the same least h,
                # then rules out the necessary small closing logarithm.
                Blo,Bhi = b*l3-(b+8)*u2,b*u3-(b+8)*l2
                lrat,urat = k*Blo/Ahi,k*Bhi/Alo
                require(lrat.numerator//lrat.denominator ==
                        urat.numerator//urat.denominator,
                        'certified floor of the log ratio')
                h_log = lrat.numerator//lrat.denominator+1
                require(h_log==h,'independent least h')
                delta_lo = E*l2-T*u3
                required_upper = F(2,2**(b+5)-1)
                require(delta_lo>required_upper,
                        'finite logarithm contradicts integral phase floor')
                margin = delta_lo/required_upper
                if smallest_log_margin is None or margin<smallest_log_margin[0]:
                    smallest_log_margin = (margin,a,b,h,k)
                count += 1
                max_h,max_T = max(max_h,h),max(max_T,T)

    ratio,a,b,h,k,w = worst
    require(ratio<F(1,300), 'reported finite-base phase margin')
    require(smallest_log_margin[0]>256, 'reported finite-base logarithm margin')
    out = dict(qualification='Uses L328 only for the infinite tail; Rhin is consumed as published, not rederived.',
               finite_cases=count,max_h=max_h,max_T=max_T,
               scopes=['k=1: 14<=b<=255','k>=2: b>=14, bk<=1023'],
               worst_ordinary_floor_ratio=str(ratio),
               worst_word=dict(a=a,b=b,h=h,k=k,phase=str(w)),
               minimum_log_margin=str(smallest_log_margin[0]),
               minimum_log_margin_word=smallest_log_margin[1:],
               conclusion='No positive ordinary integral closing for any two-run mixed word R_a^h R_b^k, a in {11,12,13}, b>=14.')
    require(count == 9705 and max_h == 1472 and max_T == 20158,
            'complete two-run finite base and extrema')
    require((a,b,h,k) == (13,14,23,48), 'closest finite-base word')
    print('two-run closing: 9705 cases, both exact methods, qualified tail comparisons')
    return out
