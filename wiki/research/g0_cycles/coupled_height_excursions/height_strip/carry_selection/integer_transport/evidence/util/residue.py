"""Complete legal residue joining, with explicit resource exhaustion."""

from math import gcd

from .model import numerator, profile, replay, valuation2


def solve(word, forcing=1, cap=600000):
    if forcing <= 0 or forcing % 2 == 0:
        raise ValueError('positive odd forcing required')
    original = profile(word)
    cut = min(range(original['t']), key=lambda i: original['H'][i])
    word = tuple(word)
    p = profile(word[cut:] + word[:cut])
    t, H, alpha = p['t'], p['H'][:p['t']], p['alpha']
    modulus, weights = p['D'] // gcd(p['D'], forcing), p['c']
    sizes = [1]
    for height in H[1:]:
        sizes.append(sizes[-1] * (height + 1))
    total = sizes[-1]
    split = min(range(1, t), key=lambda j: max(sizes[j - 1], total // sizes[j - 1])) if t > 1 else 1
    counts = []
    for q0 in range(H[0] + 1):
        states = {(q0, weights[0] * 2**q0 % modulus): (q0,)}
        for i in range(1, split):
            following = {}
            for (last, residue), prefix in states.items():
                for q in range(max(0, last + 1 - alpha[i - 1]), H[i] + 1):
                    key = (q, (residue + weights[i] * 2**q) % modulus)
                    following.setdefault(key, prefix + (q,))
            states = following
            if len(states) > cap:
                return dict(status='resource_cap', cut=cut, split=split, modulus=modulus)
        by_residue = {}
        for (last, residue), prefix in states.items():
            by_residue.setdefault(residue, []).append((last, prefix))
        right_count, answer = 0, None

        def right(i, suffix, residue):
            nonlocal right_count, answer
            if answer is not None:
                return
            if i == t:
                right_count += 1
                last = suffix[-1] if suffix else q0
                if alpha[-1] + q0 - last < 1:
                    return
                first = suffix[0] if suffix else q0
                for previous, prefix in by_residue.get((-residue) % modulus, ()):
                    if split < t and alpha[split - 1] + first - previous < 1:
                        continue
                    if split == t and alpha[-1] + q0 - previous < 1:
                        continue
                    answer = prefix + suffix
                    return
                return
            lower = max(0, suffix[-1] + 1 - alpha[i - 1]) if suffix else 0
            for q in range(lower, H[i] + 1):
                right(i + 1, suffix + (q,), (residue + weights[i] * 2**q) % modulus)
                if answer is not None:
                    return

        right(split, (), 0)
        counts.append((q0, len(states), right_count))
        if answer is not None:
            N = numerator(weights, answer)
            if forcing * N % p['D']:
                raise ValueError('residue join failed the conductor condition')
            R = forcing * N // p['D']
            path = replay(p, R, forcing)
            if path is None or path[-1] != R:
                raise ValueError('residue witness failed literal closure')
            if tuple(map(valuation2, path[:-1])) != answer:
                raise ValueError('residue witness has incorrect valuations')
            return dict(status='witness', cut=cut, split=split, modulus=modulus,
                        q=answer, N=N, R=R, path=path, counts=counts)
    return dict(status='empty', cut=cut, split=split, modulus=modulus, counts=counts)
