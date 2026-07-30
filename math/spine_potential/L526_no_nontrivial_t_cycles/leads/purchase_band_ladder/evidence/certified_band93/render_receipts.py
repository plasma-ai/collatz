#!/usr/bin/env python3
import argparse,csv,json
ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);ap.add_argument('--band92',required=True);ap.add_argument('--band93',required=True);ap.add_argument('--xstar',required=True);a=ap.parse_args();d=json.load(open(a.input))
for m,path in ((92,a.band92),(93,a.band93)):
 rows=d['bands'][str(m)]['rows']
 with open(path,'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=['x','y','K','A'],delimiter='\t');w.writeheader();w.writerows(({k:r[k] for k in w.fieldnames} for r in rows))
x=d['xstar93'];S=x['scale']
with open(a.xstar,'w') as f:
 f.write(f"Xstar93={x['X']}\nwindow_m2={x['m2']}\nB_coefficient={x['c_num']}/{x['c_den']}\n")
 f.write(f"lambda_interval=[{x['lambda_lo_num']}/{S},{x['lambda_hi_num']}/{S}]\n")
 f.write(f"wsum_interval=[{x['wsum_lo_num']}/{S},{x['wsum_hi_num']}/{S}]\n")
 f.write(f"W_interval=[{x['W_lo_num']}/{S},{x['W_hi_num']}/{S}]\n")
 f.write(f"kill_cross_product={x['kill_cross_product']}\n")
 f.write(f"stall_cross_product={x['stall_cross_product']}\n")
 for o in x['options']:
  if o['m2']>=88:f.write(f"option={o}\n")
print(f"wrote {len(d['bands']['92']['rows'])} and {len(d['bands']['93']['rows'])} rows; X={x['X']}")
