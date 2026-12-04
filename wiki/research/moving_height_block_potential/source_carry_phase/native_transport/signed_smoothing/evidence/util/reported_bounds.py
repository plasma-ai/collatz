"""Compare fresh exact outputs with the reported finite bounds."""
from fractions import Fraction as F
import json
import sys
from shared import OUT,need
from common import lam

quick='quick' in sys.argv[1:]
for prefix,heights,bounds in [
    ('center_exact',[12] if quick else [12,14],
     {12:['0.280467550','0.040175975'],14:['0.210162621','0.029393712']}),
    ('terminal_exact',[12] if quick else [12,16],
     {12:['0.089238285','0.012730621'],16:['0.026519569','0.003580461']})]:
    for h in heights:
        data=json.loads((OUT/f'{prefix}_h{h}.json').read_text())
        allow=[F(1<<(h-2))*lam[0]**(2*h),18002*F(1<<(h-1))*lam[0]**(2*h)]
        for mode in range(2):
            need(F(data['rows'][2]['costs'][mode])<F(bounds[h][mode])*allow[mode],
                 f'{prefix} h{h} mode{mode} stated upper ratio')
        need(data['N']=={12:311,14:1159,16:5118}[h],'complete source population')
        need(data['families']=={12:[97,214],14:[338,821],16:[1624,3494]}[h],
             'both stated first-block family counts')
        if prefix=='terminal_exact':
            limits={12:['0.097295491','0.013878935'],16:['0.038000607','0.005202868']}[h]
            for mode in range(2):
                need(F(data['rows'][2]['norm_costs'][mode])<F(limits[mode])*allow[mode],
                     'stated signed Cauchy bound')
            need(data['low_terminal_count']=={12:199,16:3409}[h],'count region size')
            need(all((lo>0 if h==12 else hi<0) for lo,hi in data['signed_debt_intervals_units']),
                 'whole-core signed terminal debt sign')
            if h==16:
                for mode,lower in [(0,'1.31958'),(1,'1.33514')]:
                    row=next(z for z in data['centered_isotropy_tests'] if z['mode']==mode and z['k_prime']==12)
                    need(F(row['norm_over_isotropic_lower_exact'])>F(lower),'native isotropy counterexample')
data=json.loads((OUT/'terminal_constants_cells.json').read_text())
for row,limits in zip(data['high_cells'],[['3.4105027','3.5842696'],['5.7912306','5.8084690']]):
    # The terminal checker retains the exact per-source debts. Compute the
    # exact ratio again, with the same native originals and initial bounds.
    from terminal_exact import terminal
    from local_transport import native
    initial=[0,0];debt=[0,0];bins={}
    for source in row['records']:
        z=native(int(source['x']),row['h'])
        bounds,w,start,end=terminal(z,bins)
        for mode in range(2):initial[mode]+=start[mode][1];debt[mode]+=bounds[mode][0]
    for mode in range(2):need(F(debt[mode],initial[mode])>F(limits[mode]),'high-cell terminal expansion')
scope=json.loads((OUT/'scope_checks.json').read_text())
row=next(z for z in scope['exchange_rows'] if z['x']=='1865171594038469733462965815')
need([row['difference_mod8_all'].get(str(i),0) for i in range(8)]==[237,240,221,217,246,193,236,234],
     'exact unguarded exchange histogram')
need([row['difference_mod8_admitted'].get(str(i),0) for i in range(8)]==[237,240,221,0,123,193,236,0],
     'exact guarded exchange histogram')
for toy,bound in zip(scope['slice_countertests'],['0.0048365','0.0050739']):
    need(F(toy['squared_norms'][2])>F(bound),'stated artificial-slice norm obstruction')
    limit=F('5.080e-12') if toy['n']==100 else F('5.353e-24')
    need(F(toy['centered_degree2_corr_max'])<limit,'stated centered correlation bound')
freeze=next(z for z in scope['exchange_rows'] if z['x']==str(83*(1<<72)-5))
need(freeze['largest_unweighted_bias']=={'r':84,'signed':1,'count':1},
     'single active admitted neighbor at retained freeze witness')
print('All stated exact finite intervals and counterexamples verified.')
