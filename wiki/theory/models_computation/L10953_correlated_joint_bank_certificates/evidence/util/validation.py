"""Reconstruct exact row and feature domains before reading certificates."""
from itertools import product
import json
from replay import D, ROOT, S, tuple_tree, literal_rows


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load(name):
    return json.loads((D / name).read_text())


def expected_rows():
    folder = ROOT / 'wiki/theory/models_computation'
    core = json.loads((folder / 'L9501_gated_reader_cone_obstructions/evidence/assets/branching_cores.json').read_text())[0]
    removed = {int(i) for stage in core['stages'] for i in stage}
    require(removed == {1, 4, 5, 9, 32, 36, 87, 90}, 'unchanged core exclusions')
    rows = []
    for i, nu in enumerate(core['sources']):
        if i in removed:
            continue
        sign = 1 if nu % 128 == 1 else -1
        image, rem = divmod(243 * nu - 115 * sign, 128)
        n, r1 = divmod(18 * nu - 269, 115)
        y, r2 = divmod(18 * image - 269, 115)
        require(rem == r1 == r2 == 0, 'integral paired source and image')
        require(image % 115 == 98 and image % 128 in (1, 127), 'image guards')
        require(n % 18 == 13, 'ordinary source residue')
        rows.append(dict(kind='GE331', index=i, source=n, target=y, margin=5))
    edges = json.loads((folder / 'L9496_reset_and_binary_affine_duals/evidence/assets/binary_dual.json').read_text())['edges']
    for edge in edges:
        n = edge['source']
        rows.append(dict(kind='unit65', source=n, target=S(n), margin=1))
    rows.append(dict(kind='known17', source=17, target=13, margin=1))
    x = 51978239
    for _ in range(8):
        y = S(x)
        rows.append(dict(kind='known8', source=x, target=y, margin=1))
        x = y
    for j in range(1, 31):
        for r in range(1, 31):
            q = 3 ** j
            psi = pow(2, -r - 1, q)
            if psi % 2 == 0:
                psi += q
            theta = (2 ** (r + 1) * psi - 1) // q
            n, y, k = 2 ** j * theta - 1, 2 ** r * psi - 1, j
            if n <= 1:
                continue
            if n % 3 == 0:
                n, k = S(n), k - 1
            if n <= 1 or k == 0:
                continue
            rows.append(dict(kind='swap', j=j, r=r, source=n, target=y, margin=k))
    return rows


def patterns():
    names = [('constant',), ('length',)]
    for radix, limit in ((2, 3), (3, 2)):
        for k in range(1, limit + 1):
            names += [('count', radix, ''.join(w)) for w in product(map(str, range(radix)), repeat=k)]
    names += [('val', p, a, b) for p, a, b in ((2, 1, -1), (2, 1, 1), (3, 1, 1), (3, 2, 1), (3, 1, -1), (3, 2, -1))]
    names += [('length3',)]
    names += [('complement',) + nm for nm in names[2:]]
    return names


def binary(nm):
    if nm[0] == 'complement':
        return binary(nm[1:])
    return nm[0] in ('constant', 'length') or nm[0] in ('val', 'count') and nm[1] == 2


def indices(ids, upper, label):
    require(len(ids) == len(set(ids)) and all(isinstance(i, int) and 0 <= i < upper for i in ids), label)


def weights(cert, index_key):
    require(len(cert[index_key]) == len(cert['weights']) > 0, 'weight length')
    require(all(int(w) > 0 and str(int(w)) == str(w) for w in cert['weights']), 'positive exact integer weights')


def validate_products(features, size):
    require(all(len(nm) in (1, 2) and all(isinstance(i, int) and 0 <= i < size for i in nm) for nm in features), 'product descriptor domain')


def main():
    rows = load('joint_rows.json')
    require(rows == expected_rows() and len(rows) == 1294, 'complete prescribed row list')
    require(len({(r['source'], r['target']) for r in rows}) == 1181, 'distinct endpoint pairs')
    require(max(r['source'].bit_length() for r in rows) == 61, 'source bit bound')
    require(max(r[k].bit_length() for r in rows for k in ('source', 'target')) == 77, 'endpoint bit bound')
    literal_rows(rows)
    allnames = patterns()
    expected = {
        'two_radix': allnames,
        'coupled_binary': [('base', q) for q in allnames if binary(q)] + [('pair', q, r) for q in allnames if binary(q) for r in allnames if binary(r)],
        'coupled_two_radix': [('base', q) for q in allnames] + [('pair', q, r) for q in allnames for r in allnames],
    }
    support_counts = {'two_radix': (363, 434), 'coupled_binary': (375, 1240), 'coupled_two_radix': (352, 419)}
    for name, features in expected.items():
        data = load(name + '.json')
        require(data['rows'] == rows and tuple_tree(data['features']) == tuple(features), 'complete small bank')
        for group in ('swap', 'GE_units', 'joint'):
            if group not in data:
                continue
            ids = list(range(405, 1294)) if group == 'swap' else list(range(405 if group == 'GE_units' else 1294))
            item = data[group]
            require(item['row_indices'] == ids, 'complete small test domain')
            if item.get('dual'):
                cert = item['dual']
                weights(cert, 'support')
                indices(cert['support'], len(ids), 'dual row support')
                require(len(cert['support']) == support_counts[name][group == 'joint'], 'dual support size')
            if item.get('primal'):
                cert = item['primal']
                weights(cert, 'support')
                indices(cert['support'], len(features), 'primal feature support')
                require(len(cert['support']) == 14, 'swap fit size')
    ancestor = ROOT / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence/assets/return_data.json'
    def ungate(nm):
        if nm[0] == 'F1':
            return ('F1', nm[1] % 8196)
        return (nm[0],) + tuple(i % (2 * 729 * 729) for i in nm[1:])
    pool = list(dict.fromkeys(ungate(nm) for nm in json.loads(ancestor.read_text())['pool']))
    require(len(pool) == 511, 'ungated pool size')
    data = load('branching_GE_units.json')
    require(data['rows'] == rows[:405] and tuple_tree(data['pool']) == tuple(pool), 'full calibration and branching pool')
    weights(data['primal'], 'features')
    validate_products(data['primal']['features'], 511)
    require(len(data['primal']['features']) == 264, 'calibration support size')
    for height in (30, 36, 42, 80):
        data = load(f'selected_{height}.json')
        require(tuple_tree(data['pool']) == tuple(pool), 'same branching pool')
        validate_products(data['features'], 511)
        indices(data['active_indices'], len(rows), 'selected active rows')
        for item in data['certificates']:
            cert = item['exact_selected_dual']
            require(0 < item['columns'] <= len(data['features']), 'selected prefix size')
            weights(cert, 'support')
            indices(cert['support'], len(data['active_indices']), 'selected dual support')
        if data.get('active_primal'):
            cert = data['active_primal']
            weights(cert, 'features')
            validate_products(cert['features'], 511)
            indices(cert['active_indices'], len(rows), 'partial primal rows')
            actual = {(rows[i]['source'], rows[i]['target']) for i in cert['active_indices']}
            complete = {(r['source'], r['target']) for r in rows if max(r['source'].bit_length(), r['target'].bit_length()) <= height}
            require(actual == complete, 'all distinct rows through specified height')
    subjects = load('open_subjects.json')
    require(tuple_tree(subjects['pool']) == tuple(pool), 'open subject pool')
    for key, size in (('selected_4289', 4289), ('selected_2926', 2926)):
        validate_products(subjects[key], 511)
        require(len(subjects[key]) == size, 'open subject size only, not feasibility')
    print('Exact row and feature domains reconstructed', flush=True)


if __name__ == '__main__':
    main()
