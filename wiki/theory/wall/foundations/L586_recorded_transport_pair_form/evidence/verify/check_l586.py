from importlib.util import module_from_spec, spec_from_file_location
import sys


def require(condition, label):
    if not condition:
        raise ValueError(label)


def trace(n, c, length):
    word = ""
    for _ in range(length):
        bit = n % 2
        word += str(bit)
        n = ((1 + 2 * bit) * n + c * bit) // 2
    return word, n


def census(c):
    classes = set()
    count = 0
    for e in range(1, 13):
        modulus = 2**e
        words = set()
        for r in range(modulus):
            w, end = trace(r, c, e)
            words.add(w)
            k = w.count("1")
            slope_num = 3**k
            left = c * (modulus * end - slope_num * r)
            decoded = ["0"] * e
            for power in reversed(range(k)):
                require(left > 0, "missing odd letter")
                j = (left & -left).bit_length() - 1
                decoded[j] = "1"
                left -= 3**power * 2**j
            require(left == 0 and "".join(decoded) == w, "peeling")
            delta = modulus - slope_num
            h, rem = divmod(end - r, delta)
            if rem:
                continue
            n = r + modulus * h
            require(trace(n, c, e) == (w, n), "cycle lift")
            require((n > 0) == (k > 0 and c * delta > 0), "mark")
            p = next(d for d in range(1, e + 1) if w == w[:d] * (e // d))
            root = w[:p]
            classes.add(min(root[i:] + root[:i] for i in range(p)))
        require(len(words) == modulus, "residue collision")
        count += len(words)
    print(c, count, ",".join(sorted(classes)))
    return classes


require(census(1) == census(-1), "twin inventories")
print("zero marks", 0 > 0, -0 > 0, "period-formula sign at c=+1", 2 - 1)
print("calibration images", [trace(-1 if c > 0 else 1, c, 1)[1]
                             for c in (3, -3, 5, -5)])

# Exercise the current mutation handler with no available witness.
spec = spec_from_file_location("probe_under_test", sys.argv[1])
probe = module_from_spec(spec)
spec.loader.exec_module(probe)
probe.resolve = lambda *args: None
caught = probe.mutation_battery()
print("missing-witness control", len(caught), caught[-1])
