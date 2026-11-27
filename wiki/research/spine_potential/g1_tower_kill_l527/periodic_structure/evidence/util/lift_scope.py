"""Declared finite scope and named controls for the primary-lift checks."""
import json
from pathlib import Path
from checks import check

out = Path(__file__).resolve().parents[1] / 'output'
def load(name):
    return json.loads((out / (name + '.json')).read_text())

d = load('denominator_lifts')
check(d['cases'] == 65496, 'preferred denominator finite domain')
check(sum(d['controls'].values()) == 10240, 'primary-part finite domain')
h = load('extended_height')
check(h['cases'] == 196168, 'extended height finite domain')
check(h['branches'] == {'small': 50676, 'large': 145492}, 'both height branches')
check(h['missing_bit_counterexample']['c_new'] == 33562627, 'named missing-bit counterexample')
dual = load('dual_selector')['systems']
expected = {'native': (260, 260, 0), 'negative': (138, 136, 2), 'five': (108, 106, 2)}
for name, (core, failures, hits) in expected.items():
    data = dual[name]
    check(data['counts']['core'] == core, name + ' exact factor choices')
    check(data['counts']['least_fails_size'] == failures, name + ' size failures')
    check(len(data['admissions']) == hits, name + ' control admissions')
    for hit in data['admissions']:
        check(hit['decoder'] == 'cycle', name + ' full control replay')
check(dual['native']['best_ratio']['ratio'] == '395707/219775', 'native least size ratio')
transfers = load('primary_transfer')
for row in transfers:
    check(row['old']['F'] in (9, 27, 125), 'pure-primary retained control input')
    for new in row['candidates']:
        check(not new['small'] and not new['bank'], 'control transfer fails size and bank')
        check(new['D_reduced'] == 1, 'control uses no beneficial coprime removal')
b = load('bilinear_complement')
check(b['identity_cases'] == 15542, 'distinct-factor identity domain')
check(b['central_cases'] == 183, 'central control domain')
check(b['critical_wrap']['cases'] == 61, 'shared-primary repair domain')
shared = next(row for row in b['critical_wrap']['examples'] if row['e'] == 5)
check(shared['vF1'] == shared['vF2'] == 2, 'shared-primary named witness')
print('Primary-lift finite scopes and controls checked')
