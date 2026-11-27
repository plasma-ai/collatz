"""Two expanding minimal-carry words with the same rational real carry."""
from fractions import Fraction as F


from .checks import need


def word(prefix, H):
    psi=F(5,3);P=1;Q=1;B=0;bits=[];phases=[psi]
    for u in range(H):
        bit=int(prefix[u]) if u<len(prefix) else int(psi<2)
        if bit:
            psi=(3*psi-1)/2
            B=3*B+Q;P*=3
        else:
            psi/=2
        Q*=2;bits.append(bit);phases.append(psi)
        need(P>Q,(prefix,u,'coefficient'))
        need(F(B,P)+F(Q,P)*psi==F(5,3),(prefix,u,'minimal lift'))
    residue=(-B*pow(P,-1,Q))%Q
    return bits,phases,residue,F(P,Q),F(B,P)


def run():
    for prefix in ('110','1110'):
        bits,phases,r,lam,c=word(prefix,120)
        need(min(phases)>=1 and max(phases)<=F(13,4),(prefix,'bounded phase'))
        print({'prefix':prefix,'first_30_bits':''.join(map(str,bits[:30])),
               'real_phase_start':'5/3','phase_min':float(min(phases)),
               'phase_max':float(max(phases)),'log2_lambda_120':lam.numerator.bit_length()-lam.denominator.bit_length(),
               'residue_mod_2^120':r,'residue_bit_length':r.bit_length(),
               'carry_partial':float(c),'terminal_remainder':float(F(5,3)-c)})
        m=3 if prefix=='110' else 7
        x=m
        for u,b in enumerate(bits):
            if x%2!=b:
                print({'test_integer':m,'first_parity_mismatch':u,'x':x,'requested_bit':b})
                break
            x=(3*x+1)//2 if b else x//2
    # Both representatives have ordinary positive x and real psi>1.
    # Since the second coordinate is integral, subtracting it diagonally
    # gives a representative with second coordinate zero.
    representatives=((F(4,3),-9),(F(7,3),-8))
    images=[]
    for psi,q2 in representatives:
        need(psi-q2==F(31,3),'same quotient class')
        if q2%2:
            psi1=(3*psi-1)/2; q21=(3*q2-1)//2
        else:
            psi1=psi/2; q21=q2//2
        images.append(psi1-q21)
    need(images==[F(31,2),F(31,6)],'branch quotient images')
    need((images[0]-images[1]).denominator!=1,'different frequency-1 characters')
    print({'solenoid_representatives':[(str(p),q) for p,q in representatives],
           'same_class':'(31/3,0)','branch_image_real_parameters':list(map(str,images)),
           'frequency_1_characters_differ':True})
