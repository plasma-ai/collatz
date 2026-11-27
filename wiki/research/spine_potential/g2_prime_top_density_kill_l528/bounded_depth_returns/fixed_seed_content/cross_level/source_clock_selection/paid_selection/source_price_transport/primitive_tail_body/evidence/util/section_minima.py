"""Exact first test of a height-sensitive G98 section bound; finite only."""
import json

points = [0]
rows = []
for depth in range(1, 23):
    mod = 8**depth
    inv9 = pow(9, -1, mod)
    points = [((8*y-e)*inv9) % mod for y in points for e in (0, 1)]
    least = min(y for y in points if y > 0)
    y, es = least, []
    while y % 8 in (0, 7) and len(es) <= 2*depth+10:
        e = int(y % 8 == 7)
        es.append(e)
        y = (9*y+e)//8
    if len(es) < depth:
        raise AssertionError("minimum does not realize its cylinder")
    rows.append({"depth": depth, "count": len(points), "least_positive": least,
                 "actual_steps_until_exit": len(es), "labels": es,
                 "above_2_to_depth": least >= 2**depth})
print(json.dumps(rows, indent=2))
