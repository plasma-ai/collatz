"""Fixed-original tests beyond the zero reverse-carry coefficient regime."""
import json
from math import log2
from past_cosets import select
from window_arithmetic import A,B,M,d,CORPUS,ROOT,codes,need,kernel
from flint import fmpz_mat

def ranks(bits,t,w,N):
    forward=fmpz_mat([bits[t+i:t+i+w] for i in range(N)])
    combined=fmpz_mat([bits[i:i+t+w] for i in range(N)])
    r=N-forward.rank()
    q=combined.rank()-forward.rank()
    return r,q

def main():
    assets=CORPUS/'windows/assets'
    words=codes(640)
    out=[]
    for item in json.loads((assets/'actual_sources.json').read_text()):
        name=item['code']
        bits=words[name][:item['L']]
        values=[int(item['Y0'])]
        for e in bits:
            num=A*values[-1]+M*d*e
            need(num%B==0,'same original integral path')
            values.append(num//B)
        records=[]
        for w,depths in ((8,(4,8,12,16,24,32)),(12,(4,8,12,16,20)),(16,(1,4,8,12))):
            N=2*w
            for t in depths:
                need(t+N+w-1<=len(bits),'all digits belong to retained original')
                row=select(bits,values,t,w,N,values[0]+d)
                r,q=ranks(bits,t,w,N)
                row['kernel_dimension']=r
                row['past_image_rank']=q
                if row['feasible']:
                    row['carry_bits']=int(row['backward_max']).bit_length()
                    row['below_A']=int(row['H'])<A
                    row['observed_margin_bits']=63*w+row['h']*log2(3)-(t+row['D'])*log2(A/B)-log2(int(row['H']))-log2(values[0]+d)
                records.append(row)
                print(name,'w',w,'t',t,'r/q',r,q,'H',row.get('H_bits'),
                      'cover',row.get('cover_bits'),'carry',row.get('carry_bits'),flush=True)
        out.append(dict(code=name,original=item['source'],atom_numerator=4,
                        atom_denominator=item['atom_denominator'],tests=records))
    (ROOT/'reverse_carries.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':
    main()
