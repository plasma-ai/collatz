"""Finite all-phase cylinder minima and direct ordinary-input calibration."""

TRANS = {0: {1: 1, 2: 3}, 1: {1: 2, 2: 3}, 2: {2: 3}, 3: {2: 0}}
ADV = {(mask, exponent): sum(1 << target for target in {
    TRANS[state][exponent] for state in range(4)
    if mask >> state & 1 and exponent in TRANS[state]})
       for mask in range(16) for exponent in (1, 2)}


def cylinder_minima():
    rows = [(15, 0, 0, 0)]
    output = []
    for length in range(1, 29):
        following = []
        inverses = {a: pow(3**length, -1, 1 << (a + 1))
                    for a in range(length, 2*length + 1)}
        best = None
        for mask, mass, rho, code in rows:
            for exponent in (1, 2):
                new_mask = ADV[mask, exponent]
                if not new_mask:
                    continue
                new_mass = mass + exponent
                new_rho = 3*rho + (1 << mass)
                new_code = 2*code + exponent - 1
                modulus = 1 << (new_mass + 1)
                start = (((1 << new_mass) - new_rho)
                         * inverses[new_mass]) % modulus
                if start == 1:
                    start += modulus
                if start < 3 or start % 2 != 1:
                    raise ValueError('invalid least nonbase cylinder member')
                following.append((new_mask, new_mass, new_rho, new_code))
                if best is None or start < best[0]:
                    best = start, new_code, new_mass
        rows = following
        start, code, mass = best
        word = [1 + ((code >> (length - 1 - i)) & 1) for i in range(length)]
        value = start
        for exponent in word:
            raw = 3*value + 1
            if (raw & -raw).bit_length() - 1 != exponent:
                raise ValueError('minimum cylinder does not replay literally')
            value = raw >> exponent
        output.append({'length': length, 'words': len(rows), 'minimum': start,
                       'word': ''.join(map(str, word)), 'mass': mass, 'endpoint': value,
                       'beats_square_root_power': start*start > 1 << length})

    direct = [None] * 12
    for start in range(3, 20002, 2):
        value, mask = start, 15
        for j in range(12):
            raw = 3*value + 1
            exponent = (raw & -raw).bit_length() - 1
            mask = ADV.get((mask, exponent), 0)
            if not mask:
                break
            value = raw >> exponent
            if direct[j] is None:
                direct[j] = start
    if direct != [row['minimum'] for row in output[:12]]:
        raise ValueError('direct integer minima disagree with cylinders')
    return {'census': output, 'direct_minima_through12': direct}


def native_path(start, guard=8192):
    value, mask = start, 15
    states, word = [start], []
    for _ in range(guard):
        raw = 3*value + 1
        exponent = (raw & -raw).bit_length() - 1
        mask = ADV.get((mask, exponent), 0)
        if not mask:
            return states, word, exponent
        value = raw >> exponent
        states.append(value)
        word.append(exponent)
    raise ValueError(('unfinished paired path', start, guard))


def direct_input_check():
    limit = 1 << 22
    records, rooted_records = [], []
    bands = {ratio: [] for ratio in (2, 4, 16)}
    tested = 0
    for start in range(3, limit + 1, 2):
        states, word, failed = native_path(start)
        tested += 1
        length = len(word)
        if not records or length > records[-1]['length']:
            records.append({'start': start, 'length': length, 'states': states,
                            'word': ''.join(map(str, word)), 'failed_exponent': failed})
        rooted = next((j - 1 for j, value in enumerate(states) if value < start), length)
        if not rooted_records or rooted > rooted_records[-1]['length']:
            rooted_records.append({'start': start, 'length': rooted,
                                   'word': ''.join(map(str, word[:rooted])),
                                   'states': states[:rooted + 1]})
        low = high = start
        for j, value in enumerate(states[1:], 1):
            low, high = min(low, value), max(high, value)
            for ratio, previous in bands.items():
                if high <= ratio*low and (not previous or j > previous[-1]['length']):
                    previous.append({'start': start, 'length': j, 'minimum': low,
                                     'maximum': high, 'word': ''.join(map(str, word[:j]))})
        mass = 0
        for j, exponent in enumerate(word, 1):
            mass += exponent
            if (start << (6*mass + 5)) < 3**(6*j):
                raise ValueError(('finite climbing-price failure', start, word[:j]))
    return {'limit': limit, 'tested_starts': tested, 'records': records,
            'rooted_records': rooted_records, 'band_records': bands,
            'climbing_parameters': {'theta': 6, 'constant': 5}}
