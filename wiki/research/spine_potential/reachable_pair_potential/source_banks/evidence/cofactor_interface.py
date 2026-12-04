"""Exact cofactor transport and conditional two-logarithm specialization.

The printed Bugeaud--Laurent theorem is a published, claims-checked import;
these tests verify its algebraic interface, not its proof. Modular lifts
do not simulate the astronomically large symbolic source families.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
from word_transfers import affine, follow, v2, path, greedy_blocks, require

OUT = Path(__file__).resolve().parent / "output"
OUT.mkdir(exist_ok=True)


def is_signed_power_three(x):
    a,b = abs(x.numerator),x.denominator
    j = 0
    while a%3 == 0:
        a//=3
        j+=1
    while b%3 == 0:
        b//=3
        j-=1
    return (1 if x>0 else -1,j) if a == b == 1 else None


def dependent_fuel(d, sign, j):
    t = abs(d-j)
    if not t:
        return None if sign == 1 else 1
    if sign == -1:
        return 2 if t%2 else 1
    return 1 if t%2 else 2+v2(t)


def bl_bound(d, alpha):
    height = max(math.log(max(abs(alpha.numerator),alpha.denominator)),math.log(2))
    bprime = d/height+1/math.log(3)
    bracket = max(math.log(bprime)+math.log(math.log(2))+0.4,10*math.log(2),10)
    return 48/math.log(2)**4*math.log(3)*height*bracket**2


def actual_resonances():
    sources = (27,31,41,327,703,871,3711,6171,10087,35655,52527,
               77031,77671,837799,63728127,670617279)
    output = []
    count = 0
    for n in sources:
        xs,vals = path(n)
        blocks = greedy_blocks(vals)
        rows = []
        for j in range(len(blocks)-1):
            i,w,r = blocks[j]
            t,v,rr = blocks[j+1]
            a,b,q = affine(w)
            aa,bb,qq = affine(v)
            d,dd = a-q,aa-qq
            M = d*xs[i]+b
            F0 = v2(M)
            e = F0-r*sum(w)
            require(e >= 1,"odd endpoint leaves one bit of fixed-word fuel")
            u = M//2**F0
            delta = dd*b-d*bb
            if not delta or e != v2(delta):
                continue
            s = v2(delta)
            c = delta//2**s
            z = xs[t]
            require(d*(dd*z+bb) == 2**s*(dd*3**(len(w)*r)*u-c),
                    "exact resonant cofactor transport")
            alpha = F(c,dd*u)
            newfuel = v2(dd*z+bb)
            D = len(w)*r
            dep = is_signed_power_three(alpha)
            if dep is not None:
                fuel = dependent_fuel(D,*dep)
                require(fuel is not None and newfuel == s+fuel,"exact dependent LTE")
                bound = s+fuel
            else:
                bound = s+bl_bound(D,alpha)
                require(newfuel < bound,"numerical interface sanity, not theorem verification")
            count += 1
            rows.append({"at":t,"from_word":w,"repeat":r,"to_word":v,
                         "source":n,"state":z,"old_source_fuel":F0,
                         "residual_fuel":e,"new_fuel":newfuel,"u":u,
                         "delta":delta,"alpha2":str(alpha),
                         "alpha2_log_height_float":math.log(max(abs(alpha.numerator),alpha.denominator)),
                         "dependent":dep is not None,"bound_float":bound})
        output.append({"source":n,"resonances":len(rows),"rows":rows})
    return {"count":count,"sources":output}


def special_family():
    rows = []
    for m in (0,1,2,4,8,16,32,64):
        r = 2*m+1
        h = 3*r+1
        n = (2**(h+3)-47)//9
        u = (n+7)//16
        # U=(2,1) -> V=(1,2): alpha2=1/u carries the huge recharge.
        require(v2(9*u-1) == h-1,"variable-height input supplies recharge")
        # V^r -> single (3): alpha2=13/5 is fixed and d=2r grows.
        end = 2*9**r-5
        require(v2(3*end+1) == 3,"actual next valuation")
        f = 1+v2(13-5*9**r)
        require(f == v2(-5*end+1),"fixed-height next-center formula")
        rows.append({"m":m,"r":r,"h":h,"U_to_V_u":u,
                     "U_to_V_alpha_height_float":math.log(u),
                     "V_to_3_alpha2":"13/5","V_to_3_fuel":f,
                     "V_to_3_BL_upper_float":1+bl_bound(2*r,F(13,5))})
    return rows


def lifted_exponents():
    # Order of 9 mod 2^h is 2^(h-3), h>=3. The target 13/5 is 1 mod 8.
    r = 0
    rows = []
    for h in range(3,201):
        mod = 2**h
        require((5*pow(9,r,mod)-13)%mod == 0,"current exact 2-adic root")
        if h in (4,8,12,16,24,32,48,64,96,128,160,200):
            require(r%2 == 1,"symbolic recharge family's odd r")
            level = h
            while (5*pow(9,r,2**(level+1))-13)%2**(level+1) == 0:
                level += 1
                require(level < 4*h+20,"diagnostic valuation cap")
            rows.append({"h":h,"least_nonnegative_r":r,"r_bits":r.bit_length(),
                         "exact_fuel":1+level,"fuel_over_log2_r_float":(1+level)/math.log2(r+1)})
        lifts = [rr for rr in (r,r+2**(h-3))
                 if (5*pow(9,rr,2**(h+1))-13)%2**(h+1) == 0]
        require(len(lifts) == 1,"unique order-lift")
        r = lifts[0]
    return rows


def exact_control_checks():
    # Rational certificate sufficient for the C-strength implication.
    require(F(63,64)**2 > F(29,30),"positive cycles of minimum >=21 contract too slowly")
    require(F(29,20)**3 > 3,"Z-star <29/30 using p-star<4/3")
    small = [{"source":n,"path":path(n)[0]} for n in range(1,20,2)]
    # The omitted-original-source tail already defeats fixed-factor contraction.
    require(F(195,196)**2 > F(29,30),"tail y>=65 has loss ratio >Z-star at time zero")
    pair_rows = []
    rectangles = []
    for n in (19,56,18):
        x,A,B,Q = n,1,0,1
        states = [x]
        word = []
        for k in range(6):
            odd = x%2
            word.append(odd)
            if odd:
                A,B = 3*A,3*B+Q
            Q *= 2
            x = (3*x+1)//2 if odd else x//2
            states.append(x)
            require(Q*x == A*n+B,"original affine pair coordinate")
            if k == 3 and n in (19,56):
                rectangles.append((A,B,Q,x))
        residue = (-B*pow(A,-1,Q))%Q
        actual = [y for y in range(1,65) if y%Q == residue]
        require(actual == [n] and x == 26,"full guarded singleton")
        pair_rows.append({"source":n,"word":word,"A":A,"B":B,"Q":Q,
                          "source_weight":str(F(1,n*n)),"path":states})
    real_overlap = min(F(B+A,Q) for A,B,Q,x in rectangles)-max(F(B,Q) for A,B,Q,x in rectangles)
    conductor=math.lcm(*(A for A,B,Q,x in rectangles))
    intersection=[r for r in range(conductor) if all((Q*r-B)%A == 0 for A,B,Q,x in rectangles)]
    overlap=real_overlap*F(len(intersection),conductor)
    require(overlap == F(1,48) and all(x == 11 for A,B,Q,x in rectangles),
            "derived real/ternary overlap retained")
    for n in range(1,65,2):
        xn,xm=n,3*n+1
        cn,cm=F(1),F(1)
        for k in range(1,9):
            for which in (0,1):
                x = xn if which == 0 else xm
                odd = x%2
                yy = (3*x+1)//2 if odd else x//2
                cc = F(3 if odd else 1,2)
                if which == 0:
                    xn,cn = yy,cn*cc
                else:
                    xm,cm = yy,cm*cc
            require(xn == xm and cn == 3*cm,"persistent two-source clock identity")
    return {"small_cycle_minimum_paths":small,"tail_ratio_lower":str(F(195,196)**2),
            "singleton_pairs":pair_rows,"rectangle_overlap":"1/48",
            "Z_star_upper":"29/30","five_map_squared_diagonal":str(F(1,4)+F(25,20))}


def prime_free_repairs():
    def v3(n):
        n=abs(n)
        require(n>0,"nonzero v3")
        j=0
        while n%3 == 0:
            n//=3
            j+=1
        return j
    rows=[]
    for m in (0,1,2,4,8,16,32,64):
        r=2*m+1
        h=3*r+1
        n=(2**(h+3)-47)//9
        xs=follow(n,(2,1)+(1,2)*r)
        z=xs[-1]
        old=z+5
        new=-5*z+1
        require(old == 2*9**r and v3(old) == 2*r,"old center stores pure 3-power")
        require(v3(new) == 0,"switch releases all stored 3-power")
        old_free=abs(old)//3**v3(old)
        new_free=abs(new)//3**v3(new)
        require(old_free == 2,"old prime-free bank is constant")
        rows.append({"m":m,"r":r,"old_3_free_part":old_free,"new_3_free_part":new_free,
                     "switch_determinant":-26,"bank_jump_log2_float":math.log2(new_free/old_free)})
    invariants=[]
    for n in (27,703,77671,3**8,3**16):
        xs,vals=path(n)
        A,B,Q=1,0,1
        for k,a in enumerate(vals):
            A,B,Q=3*A,3*B+Q,Q*2**a
            value=Q*xs[k+1]-B
            require(value == A*n,"moving-center full affine numerator")
            require(value//3**v3(value) == n//3**v3(n),"moving-center 3-free invariant")
        invariants.append({"source":n,"steps":len(vals),"3_free_invariant":n//3**v3(n)})
    return {"fixed_center_release":rows,"moving_center_invariant":invariants}


if __name__ == "__main__":
    result = {"actual_resonances":actual_resonances(),"special_family":special_family(),
              "lifted_exponents":lifted_exponents(),"controls":exact_control_checks()}
    result["prime_free_repairs"]=prime_free_repairs()
    (OUT/"cofactor_tests.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({"resonance_count":result["actual_resonances"]["count"],
                      "special_family":result["special_family"],
                      "lifted_exponents":result["lifted_exponents"],
                      "controls":result["controls"]},indent=2))
