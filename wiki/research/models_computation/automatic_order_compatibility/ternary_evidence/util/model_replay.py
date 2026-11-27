"""Replay finite candidate models and their literal counterexamples."""
from functools import lru_cache


def require(ok, message):
    if not ok:
        raise ValueError(message)


def shortcut(n):
    return n // 2 if n % 2 == 0 else (3*n+1)//2


def required_width(edges):
    maximum = max(max(n, shortcut(n)) for n in edges)
    length, bound = 1, 3
    while maximum >= 3:
        maximum //= 3
        length += 1
        bound = 3*bound+3
    return (9*bound+3*length+3).bit_length()


def check_model(record, kind, family):
    seeds = {int(k): tuple(v) for k, v in record["seeds"].items()}
    require(set(seeds) == {1, 2}, "Both leading seeds are required")
    require(all(len(v) == 3 for v in seeds.values()), "Seed dimension")
    if family == "copy_reset":
        for field in ("selectors", "scales", "shifts"):
            rows = record[field]
            require(len(rows) == 3 and all(len(row) == 3 for row in rows),
                    "Three trit updates with three coordinates")
            bound = 2 if field == "selectors" else 3
            require(all(isinstance(x, int) and 0 <= x <= bound for row in rows for x in row),
                    "Copy/reset coefficient domain")
        require(all(0 <= x <= 3 for v in seeds.values() for x in v), "Seed bound")
        require(len(record["output"]) == 3, "Output dimension")
        require(all(0 <= x <= 3 for x in record["output"]
                    + [record["length_weight"], record["constant"]]), "Output bound")
    else:
        matrices = record["matrices"]
        require(len(matrices) == 3 and all(len(m) == 3 for m in matrices),
                "Three affine matrices")
        for matrix in matrices:
            require(all(len(row) == 3 for row in matrix), "Matrix dimension")
            require(matrix[-1] == [0, 0, 1], "Affine final coordinate")
            require(all(0 <= x <= 2 for row in matrix for x in row), "Matrix bound")
        require(all(v[-1] == 1 and all(0 <= x <= 2 for x in v) for v in seeds.values()),
                "Affine seeds")

    @lru_cache(None)
    def vector(n):
        if n in seeds:
            return seeds[n], 1
        parent, digit = divmod(n, 3)
        old, length = vector(parent)
        if family == "copy_reset":
            new = tuple(record["scales"][digit][i] * old[record["selectors"][digit][i]]
                        + record["shifts"][digit][i] for i in range(3))
        else:
            new = tuple(sum(a*b for a, b in zip(row, old))
                        for row in record["matrices"][digit])
        return new, length+1

    def value(n):
        v, length = vector(n)
        if family == "affine_matrix":
            return v[0]
        if n == 1:
            return 0
        return (sum(a*b for a, b in zip(record["output"], v))
                + record["length_weight"]*length + record["constant"])

    edges = record["edges"]
    require(edges == sorted(set(edges)) and bool(edges), "Unique ordered finite edges")
    require(all(n > 1 and n % 3 for n in edges), "Finite unit domain")
    require(all(value(n)-value(shortcut(n)) >= int(n % 2 == kind) for n in edges),
            "Candidate must satisfy its defining finite edges")
    claimed = record["new_failures"]
    require(bool(claimed), "Counterexamples must be present")
    actual = []
    for n in range(2, 4097):
        if n % 3 and value(n)-value(shortcut(n)) < int(n % 2 == kind):
            actual.append(n)
            if len(actual) == len(claimed):
                break
    require(actual == claimed, "Exact first integer counterexamples")
    return len(edges), len(actual)


def check_models(data):
    for family in ("copy_reset", "affine_matrix"):
        rows = data[family]
        require([row["kind"] for row in rows] == [0, 1], "Both strict kinds")
        for row in rows:
            expected_dimension, expected_bound = (3, 3) if family == "copy_reset" else (2, 2)
            require((row["dimension"], row["bound"]) == (expected_dimension, expected_bound),
                    "Declared finite template")
            require(len(row["models"]) == 2, "Two failed candidates per strict kind")
            for model in row["models"]:
                check_model(model, row["kind"], family)
    rows = data["copy_reset_instances"]
    require([row["kind"] for row in rows] == [0, 1], "Both undecided instances")
    for row in rows:
        require(row["dimension"] == row["bound"] == 3, "Copy/reset instance bounds")
        require(row["edges"] == sorted(set(row["edges"])), "Instance edge uniqueness")
        require(len(row["edges"]) == 26, "Each retained instance has 26 edges")
        require(all(n > 1 and n % 3 for n in row["edges"]), "Instance unit domain")
        require(required_width(row["edges"]) == row["width"], "Exact bit-vector width")
        source = data["copy_reset"][row["kind"]]["models"][-1]
        require(row["edges"] == sorted(set(source["edges"] + source["new_failures"])),
                "Instance contains the candidate's constraints and all new failures")
