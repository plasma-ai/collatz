"""Exact rank-at-most-two coset selection, including integer lift costs.

The projected closest-vector distance is a lower bound for every full
coefficient norm in the prescribed coset.  A separate exact-zero lattice
rounding supplies an upper bound.  No uniform rate is presumed.
"""
import json
from fractions import Fraction as F

from flint import fmpz_mat

from window_arithmetic import A, B, M, d, c0, CORPUS, ROOT, codes, need, kernel
from past_cosets import vp, dot, gs, ceil_sqrt


def near(x):
    return (2*x.numerator+x.denominator)//(2*x.denominator)


def axpy(x, n, y):
    return [a+n*b for a,b in zip(x,y)]


def linear(coeffs, rows):
    return [sum(c*row[j] for c,row in zip(coeffs,rows))
            for j in range(len(rows[0]))]


def select(bits, values, t, w, N, cap):
    D=N-1
    K=fmpz_mat(kernel(bits,t,w,N))
    pairs=[]
    for m in range(N):
        U=A**m*B**(D-m)
        V=sum(A**(m-1-j)*B**(D-m+j)*bits[t+j] for j in range(m))
        need(B**D*values[t+m] == U*values[t]+M*d*V,'affine lift identity')
        pairs.append([U,V])
    phi=fmpz_mat(pairs)
    hh,tt=(K*phi).hnf(transform=True)
    need(tt*(K*phi)==hh and abs(int(tt.det()))==1,'full quotient image basis')
    lifted=tt*K
    lifts=[list(map(int,lifted.tolist()[i])) for i in range(K.nrows())
           if any(hh[i,j] for j in range(2))]
    rank=len(lifts)
    need(rank in (1,2),'positive tested quotient dimension')

    smaller=kernel(bits,t,w+1,N-1)
    zero=[]
    for hrow in smaller:
        zero.append([-A*hrow[0]]+[B*hrow[i-1]-A*hrow[i] for i in range(1,N-1)]
                    +[B*hrow[-1]])
    E=fmpz_mat(zero).lll()
    zero=[list(map(int,row)) for row in E.tolist()]
    need(len(zero)+rank==K.nrows(),'full deflated kernel dimension')
    need(E*phi == fmpz_mat(len(zero),2),'exact-zero image')
    need(fmpz_mat(zero+lifts).hnf()==K.hnf(),'exact integral lifts span the full kernel')
    eo,en=gs(zero)

    def project(row):
        out=list(map(F,row))
        for ortho,norm in zip(eo,en):
            out=axpy(out,-dot(row,ortho)/norm,ortho)
        return out

    h=40*t-1
    modulus=3**(h+1)
    past=[M*d*sum(A**(t-1-j)*B**j*bits[i+j] for j in range(t))
          *pow(B,-t,modulus)%modulus for i in range(N)]
    residues=[dot(row,past)%modulus for row in lifts]
    g=min((vp(x,3) for x in residues if x),default=h+1)
    if g>h:
        return dict(t=t,w=w,N=N,image_rank=rank,feasible=False,g=g)
    pivot=next(i for i,x in enumerate(residues) if x and vp(x,3)==g)
    lifts[0],lifts[pivot]=lifts[pivot],lifts[0]
    residues[0],residues[pivot]=residues[pivot],residues[0]
    p=modulus//3**g
    inverse=pow(residues[0]//3**g,-1,p)
    target=linear([3**(h-g)*inverse%p],[lifts[0]])
    qlifts=[linear([p],[lifts[0]])]
    if rank==2:
        mul=residues[1]//3**g*inverse%p
        qlifts.append(axpy(lifts[1],-mul,lifts[0]))
    projected=[project(row) for row in qlifts]

    iterations=0
    if rank==2:
        while True:
            iterations+=1
            need(iterations<20000,'bounded Gauss reduction run')
            if dot(projected[1],projected[1]) < dot(projected[0],projected[0]):
                projected.reverse(); qlifts.reverse()
            mul=near(dot(projected[0],projected[1])/dot(projected[0],projected[0]))
            if mul==0:
                break
            projected[1]=axpy(projected[1],-mul,projected[0])
            qlifts[1]=axpy(qlifts[1],-mul,qlifts[0])
    qo,qn=gs(projected)
    target_projection=project(target)
    trial=target_projection[:]
    babai=[0]*rank
    for i in reversed(range(rank)):
        babai[i]=near(dot(trial,qo[i])/qn[i])
        trial=axpy(trial,-babai[i],projected[i])
    radius=dot(trial,trial)
    need(radius<=sum(qn)/4,'projected covering certificate')
    if rank==1:
        choices=[babai]
    else:
        need(qn[1]>=F(3,4)*qn[0],'Gauss reduced Gram lower bound')
        need(radius<qn[1],'complete constant-size closest-vector enumeration')
        alpha=dot(target_projection,qo[1])/qn[1]
        floor=alpha.numerator//alpha.denominator
        choices=[]
        for z1 in range(floor-1,floor+3):
            residual=axpy(target_projection,-z1,projected[1])
            z0=near(dot(residual,projected[0])/qn[0])
            choices.append([z0,z1])
    best=None
    for choice in choices:
        residual=axpy(target_projection,-1,linear(choice,projected))
        distance=dot(residual,residual)
        if best is None or distance<best[0]:
            best=(distance,choice)
    distance,choice=best
    result=axpy(target,-1,linear(choice,qlifts))
    for row,ortho,norm in reversed(list(zip(zero,eo,en))):
        result=axpy(result,-near(dot(result,ortho)/norm),row)
    need(dot(result,past)%modulus==3**h,'prescribed residue after full lift')
    need(all(dot(result,bits[t+j:t+j+N])==0 for j in range(w)),
         'full integral forward kernel')
    Z=dot(result,values[t:t+N])
    need(vp(Z,3)==h and Z%B**w==0,'actual nonzero lifted form')
    H=sum(map(abs,result))
    lower=ceil_sqrt(distance)
    upper=ceil_sqrt(N*(distance+sum(en)/4))
    cover=ceil_sqrt(F(N,4)*(sum(qn)+sum(en)))
    need(lower<=H<=upper<=cover,'all-vector lower and constructed upper bounds')
    need(dot(result,result)<=distance+sum(en)/4,'orthogonal lift cost')
    need(B**(w+t+D)*3**h <= H*A**(t+D)*cap,'same full original source cost')
    return dict(t=t,w=w,N=N,image_rank=rank,feasible=True,g=g,
                lower_H=str(lower),lower_bits=lower.bit_length(),H=str(H),H_bits=H.bit_length(),
                target_upper=str(upper),upper_bits=upper.bit_length(),
                covering_upper=str(cover),cover_bits=cover.bit_length(),
                zero_lift_cover_bits=ceil_sqrt(F(N,4)*sum(en)).bit_length(),
                distance_squared=[str(distance.numerator),str(distance.denominator)],
                quotient_gs_squared=[[str(x.numerator),str(x.denominator)] for x in qn],
                coefficients=result,Z=str(Z),source_cap=str(cap),gauss_iterations=iterations,
                no_positive_paid_margin=True)


def main():
    assets=CORPUS/'windows/assets'
    words=codes(640)
    output={'native':[],'control':[],'periodic':[]}
    for item in json.loads((assets/'actual_sources.json').read_text()):
        name=item['code']; bits=words[name][:item['L']]
        values=[int(item['Y0'])]
        for bit in bits:
            num=A*values[-1]+M*d*bit
            need(num%B==0,'one unchanged integral source')
            values.append(num//B)
        rows=[]
        for w,t in ((8,8),(8,12),(8,16),(8,24),(8,32),(12,16)):
            row=select(bits,values,t,w,2*w,values[0]+d)
            rows.append(row)
            print(name,w,t,'rank',row['image_rank'],'lower/H/upper/cover',
                  row.get('lower_bits'),row.get('H_bits'),row.get('upper_bits'),
                  row.get('cover_bits'),flush=True)
        output['native'].append(dict(code=name,original=item['source'],
                                     atom_denominator=item['atom_denominator'],tests=rows))
    y=1; bits=[]; values=[M*y+c0]
    for _ in range(64):
        bit=-(A*y+c0)*pow(d,-1,B)%B
        y=(A*y+c0+d*bit)//B
        bits.append(bit);values.append(M*y+c0)
    for t in (1,4,8,16):
        row=select(bits,values,t,8,16,values[0]+d*(B-1))
        output['control'].append(row)
        print('control',t,row.get('lower_bits'),row.get('H_bits'),row.get('upper_bits'),flush=True)
    source=json.loads((assets/'periodic_source.json').read_text())
    word=json.loads((assets/'large_index.json').read_text())[1]['word']
    bits=(word*((source['L']+len(word)-1)//len(word)))[:source['L']]
    values=[int(source['Y0'])]
    for bit in bits:
        num=A*values[-1]+M*d*bit
        need(num%B==0,'same periodic original')
        values.append(num//B)
    for t in (1,4,8,16):
        row=select(bits,values,t,6,12,values[0]+d)
        output['periodic'].append(row)
        print('periodic',t,row.get('image_rank'),row.get('lower_bits'),row.get('H_bits'),
              row.get('upper_bits'),flush=True)
    (ROOT/'quotient_selection.json').write_text(json.dumps(output,indent=2)+'\n')


if __name__=='__main__':
    main()
