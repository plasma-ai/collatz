from .checks import emit

"""Test exact coefficient-height reduction with full native integer lifts."""
from .kernel_checks import path, twisted

def run():
    for seed, J in ((27, 12), (703, 12), (2 ** 61 - 1, 32), (2 ** 127 - 1, 32)):
        z, k, e = path(seed, limit=128, stop_drop=False)
        t = J // 3
        row = twisted(z[:J + 1], k[:J], e[:J], t, J - t, reduce_l1=True)
        emit(seed=str(seed), J=J, t=t, source_zero_first=row['normal']['first_reduced_source_zero'], euclidean=row['image_rows'], l1=row['l1_rows'])
