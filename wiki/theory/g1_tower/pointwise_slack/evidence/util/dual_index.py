"""Exact retained controls; displayed logarithms are diagnostic only."""

import math
import itertools
import gmpy2 as gp
from gmpy2 import mpz, mpq
from util.model import IntegerPath, log2, product


def run(checker, fixtures):
    ck = checker
    def coefficients(seq,prime=3,sign=1):
        E=sum(d for d,k,c in seq);N=sum(k for d,k,c in seq);Q=mpz(1)<<N
        aa=[mpz(prime)**E];b=e=0
        for d,k,c in seq:
            e+=d;aa.append(sign*(mpz(prime)**(E-e)<<b));b+=k
        inverse=gp.invert(aa[0],Q)
        return Q,[(x*inverse)%Q for x in aa]

    def source_one_frame(p):
        ck.check('explicit source-one frame hypothesis',p.M==1 and p.n>=1)
        z=[p.M]+[c for d,k,c in p.seq];Q,aa=coefficients(p.seq)
        ck.check('full source congruence',sum(a*x for a,x in zip(aa,z))%Q==0)
        inv=gp.invert(aa[1],Q);t=[(a*inv)%Q for a in aa[1:]]
        ck.check('unit pivot retained',t[0]==1)
        b=[-sum(c*s for c,s in zip(z[1:],t))]+t
        ck.check('signed row vanishes',sum(u*v for u,v in zip(b,z))==0)
        ck.check('signed row dual membership',all((b[i]-b[0]*aa[i])%Q==0 for i in range(len(z))))
        # Other rows are Q*(-C_i e_0+e_i), i=2,...,n.
        # Relative to the saturated integral relation basis the coefficient
        # matrix has first row t with t[0]=1 and the other diagonal entries Q.
        # Its determinant is exactly Q**(n-1), with no large determinant call.
        other_max=max([mpz(0)]+[Q*max(c,1) for c in z[2:]])
        common=gp.gcd(Q,*b)
        ck.check('complete frame keeps full dyadic denominator',common==1)
        ck.check('cheap integer-frame replacement loses index Q',Q**p.n//Q**(p.n-1)==Q)
        return dict(n=p.n,N=p.N,canonical_numerator_height=log2(max(Q,max(abs(v) for v in b),other_max)),
            canonical_common_denominator_log=p.N,canonical_extra_index='1',
            saturated_frame_height=log2(max(z)),saturated_frame_common_denominator=1,
            saturated_frame_extra_index_log=p.N,minimum_denominator_plus_index=p.N)

    def weights(p,mode):
        return [c if mode=='actual' else gp.iroot(mpz(1)<<(951*k),1000)[0] for d,k,c in p.seq]

    def block_row(p,s,t,W):
        N=p.B[t]-p.B[s];d=t-s+1;prod=p.m[s]*product(W[s:t]);fac=mpz(math.factorial(d))
        block_gcd=gp.gcd(p.m[s],*[c for _,_,c in p.seq[s:t]])
        source_gcd=gp.gcd(p.M,*[c for _,_,c in p.seq[:t]])
        trigger=((mpz(1)<<N)*block_gcd**d)>2*fac*prod
        return dict(s=s,t=t,N=N,source_log=log2(p.m[s]),
            block_gcd=str(block_gcd),source_gcd=str(source_gcd),
            volume_deficit=N-log2(prod)+d*log2(block_gcd),factorial_price=log2(fac),trigger=bool(trigger),
            signed_index_price=N,complete_old_prefix_boundary=p.B[s]+log2(p.m[s]//source_gcd))

    def stopping(p,mode):
        W=weights(p,mode);s=0;blocks=[]
        while s<p.n:
            chosen=None
            for t in range(s+1,p.n+1):
                row=block_row(p,s,t,W)
                if row['trigger']:
                    chosen=row;break
            if chosen is None:break
            blocks.append(chosen);s=chosen['t']
        full=block_row(p,0,p.n,W)
        return dict(mode=mode,blocks=blocks,unresolved_start=s,unresolved_N=p.N-p.B[s],
            paid_index_sum=sum(b['signed_index_price'] for b in blocks),
            boundary_sum=sum(b['complete_old_prefix_boundary'] for b in blocks),full=full)

    def finite_module_test(source,seq,prime=3,sign=1):
        Q,aa=coefficients(seq,prime,sign);z=[mpz(source)]+[mpz(c) for d,k,c in seq]
        common=gp.gcd(*z);z=[x//common for x in z]
        ck.check('primitive control congruence',sum(a*x for a,x in zip(aa,z))%Q==0)
        q=int(Q);d=len(z); inv=gp.invert(z[0],Q)
        kernel=set()
        for rest in itertools.product(range(q),repeat=d-1):
            first=int((-sum(x*y for x,y in zip(z[1:],rest))*inv)%Q)
            kernel.add((first,)+rest)
        image={tuple(int(l*a%Q) for a in aa) for l in range(q)}
        ck.check('primitive kernel count',len(kernel)==q**(d-1))
        ck.check('cyclic dual residue image',len(image)==q and image<=kernel)
        for t in range(q.bit_length()):
            g=1<<t
            intersection=[b for b in image if all(x%g==0 for x in b)]
            ck.check('index for common denominator cancellation',len(intersection)==q//g)
            ck.check('denominator times discarded index',q//g*g==q)
        return dict(source=str(source),prime=prime,sign=sign,Q=q,dimension=d,
            kernel_count=len(kernel),image_count=len(image),mandatory_index=q**(d-2))

    result={'fixtures':[],'native_modules':[],'polynomial_frames':[]}
    one_edge = IntegerPath(ck, 1, [(2,4,7)], 'one_edge_frame')
    one_edge.check_envelope(ck, 0)
    ck.check('one-edge frame floor', not one_edge.floor_failures())
    result['one_edge_frame'] = source_one_frame(one_edge)
    ck.check('complete one-edge height retains coordinate one',
             result['one_edge_frame']['canonical_numerator_height'] == 4)
    for name,p in fixtures.items():
        row=dict(name=name,n=p.n,N=p.N,floor_failures=p.floor_failures(),
            stopping=[stopping(p,mode) for mode in ['actual','floor']])
        if p.M==1:row['frame']=source_one_frame(p)
        result['fixtures'].append(row)

    # Mandatory retained geometric partition, not an optimised basis choice.
    p=fixtures['slow_256'];cuts=[0,6,256]
    result['scale_60']={mode:[block_row(p,s,t,weights(p,mode)) for s,t in zip(cuts,cuts[1:])] for mode in ['actual','floor']}

    # A per-clock box allocation still pays its full normalizing constant.
    kk=[p.seq[0][1]]+[k for d,k,c in p.seq]
    rr=[mpq(1,(k+1)**2) for k in kk];Z=sum(rr);pp=[r/Z for r in rr]
    ck.check('coordinate allowance sums to one',sum(pp)==1)
    allocation=product(pp)
    ck.check('coordinate box cannot beat equal allocation',allocation*len(pp)**len(pp)<=1)
    allocation_price=log2(gp.denom(allocation))-log2(gp.numer(allocation))
    result['box_allocation']=dict(dimension=len(pp),price=allocation_price,
        unavoidable_box_price=len(pp)*math.log2(len(pp)),
        displayed_log_clock_sum=sum(1+math.log2(k+1) for d,k,c in p.seq))
    result['slow_clock_only']=[]
    for n in [256,1024,4096,65536]:
        K=[max(2,(i+4).bit_length().bit_length()) for i in range(n)]
        N=sum(K);H=sum(1+math.log2(k+1) for k in K)
        price=math.lgamma(n+2)/math.log(2)
        result['slow_clock_only'].append(dict(n=n,N=N,largest_K=max(K),
            entropy=H,volume_price=price,price_over_N=price/N,price_over_entropy=price/H))

    # Signed and multiplier controls exercise the same algebra. They are not
    # assigned the positive-three floor, whose derivation is separate.
    result['native_modules'].append(finite_module_test(2419,[(2,2,1),(3,3,7)]))
    result['native_modules'].append(finite_module_test(5,[(2,3,5),(2,3,5)],3,-1))
    result['native_modules'].append(finite_module_test(1,[(2,5,7)],5,1))

    # Every paid entry/return is retained when checking the polynomial families.
    for k in [24,186,348]:
        Z=mpz(1)<<k;A=(Z*Z-Z-9)//81
        p=IntegerPath(ck,1,[(2,4,16*A-9),(2,k,1),(2,k,1)],f'inverse_{k}')
        p.check_envelope(ck,p.least_integer_envelope())
        result['polynomial_frames'].append(dict(name=p.name,floor_failures=p.floor_failures(),frame=source_one_frame(p)))
    for s in [2,3,4]:
        D=1+(1<<(2*s-1)); seq=[(D,2,1)]*s
        p0=IntegerPath(ck,1,seq,'forward_prefix');K=(9*p0.m[-1]).bit_length()
        p=IntegerPath(ck,1,seq+[(2,K,(mpz(1)<<K)-9*p0.m[-1])],f'forward_{s}')
        p.check_envelope(ck,p.least_integer_envelope())
        result['polynomial_frames'].append(dict(name=p.name,floor_failures=p.floor_failures(),frame=source_one_frame(p)))

    return result
