import csv, collections, os
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output', 'block_census_results_exit_tree.tsv')), delimiter='\t'))
raw = [r for r in rows if r['scope']=='raw']
# per length: per (parity, m8) cell -> [A, B]
tab = collections.defaultdict(lambda: collections.defaultdict(lambda: [0,0]))
for r in raw:
    L = int(r['stretch_length']); cell = (r['entry_depth_parity'], r['entry_m_mod8'])
    k = 0 if r['exit_type'].startswith('A') else 1
    tab[L][cell][k] += int(r['count'])
for L in sorted(tab):
    if L > 5: continue
    tot = sum(a+b for a,b in tab[L].values()); A = sum(a for a,b in tab[L].values())
    print(f"L={L} total={tot} typeA_share={A/tot:.4f}")
    for cell, (a,b) in sorted(tab[L].items(), key=lambda kv: -(kv[1][0]+kv[1][1]))[:6]:
        n = a+b
        print(f"   cell(par={cell[0]}, m%8={cell[1]}): n={n} ({n/tot:.3f} of stratum) A-share={a/n:.4f}")
