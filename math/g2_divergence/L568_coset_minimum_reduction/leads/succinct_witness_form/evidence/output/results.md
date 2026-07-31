# Succinct-witness toy probe

Mode: **full**. Overall success: **True**.

| D | sign | anchor | period | windows | small below half | max zero-runs |
|---:|:---:|---:|---:|---:|---:|---:|
| 5 | +1 | 1 | 4 | 16 | 2 | 1 |
| 13 | +1 | 8 | 12 | 144 | 6 | 3 |
| 7153 | +1 | 2201 | 1705 | 2907025 | 862 | 421 |
| 7153 | -1 | 4952 | 1705 | 2907025 | 843 | 421 |

## N3 obstruction witnesses

```json
[
  {
    "D": 5,
    "anchor": 1,
    "coset_minimum": 1,
    "floor": 3,
    "maximal_zero_run_count": 1,
    "small_representative_count": 2
  },
  {
    "D": 13,
    "anchor": 8,
    "coset_minimum": 1,
    "floor": 7,
    "maximal_zero_run_count": 3,
    "small_representative_count": 6
  },
  {
    "D": 7153,
    "anchor": 2201,
    "coset_minimum": 1,
    "floor": 3577,
    "maximal_zero_run_count": 421,
    "small_representative_count": 862
  },
  {
    "D": 7153,
    "anchor": 4952,
    "coset_minimum": 11,
    "floor": 3577,
    "maximal_zero_run_count": 421,
    "small_representative_count": 843
  }
]
```

The small-representative count equals the accepted-offset count.  It is
not the maximal-zero-run census, which counts only run-closing odd
states below half the conductor.

## Limitations

* No asymptotic windowed lower bound is tested or implied.
* Polynomial-time recognition of L568's exact wall-relevant family is not tested.
* The full all-instance emptiness fragment is not decided.
