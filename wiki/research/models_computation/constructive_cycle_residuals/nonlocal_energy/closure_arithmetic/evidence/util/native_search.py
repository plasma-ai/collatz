"""Native path pools and exact joining for optional discovery runs."""

from flows import orbit
from checks import require


def paths(height, length):
    result, vertex_indices = [], {}
    for n in range(5, height + 1, 2):
        if n % 3 == 0:
            continue
        path, word = [n], []
        for _ in range(length):
            y, exponent = orbit(path[-1])
            if y <= 3 or y in path:
                break
            path.append(y)
            word.append(exponent)
            if y > height:
                continue
            mask = 0
            for vertex in path:
                if vertex not in vertex_indices:
                    vertex_indices[vertex] = len(vertex_indices)
                mask |= 1 << vertex_indices[vertex]
            result.append(
                dict(start=n, end=y, path=tuple(path), word=tuple(word), mask=mask)
            )
    return result


def joining(starts, ends, limit=1000):
    boundary, used, seen_ends = set(starts) | set(ends), set(), set()
    result = []
    for a in starts:
        path, word = [a], []
        for _ in range(limit):
            y, exponent = orbit(path[-1])
            path.append(y)
            word.append(exponent)
            if y <= 3 or y in path[:-1]:
                return None
            if y in boundary:
                if y not in ends or y in seen_ends:
                    return None
                break
        else:
            return 'timeout'
        if used.intersection(path):
            return None
        used.update(path)
        seen_ends.add(path[-1])
        result.append(dict(path=path, word=word))
    require(seen_ends == set(ends), 'four distinct actual end hits')
    return result
