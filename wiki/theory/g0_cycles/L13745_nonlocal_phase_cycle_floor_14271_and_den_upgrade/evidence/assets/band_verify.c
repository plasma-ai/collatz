/* Exhaustive C11 shortcut descent verifier for L13745.
 *
 * Verifies three exact ranges under the shortcut map T(x) = x/2 (x even),
 * (3x + 1)/2 (x odd), guarding every odd step with x <= (UINT64_MAX - 1) / 3
 * so the unhalved numerator 3x + 1 fits in uint64_t without overflow:
 *   1. Base descent: every odd seed in [3, 2^24) descends below itself
 *      (together with even halving, every 1 <= x <= 2^24 reaches 1).
 *   2. Lower-gap descent: every odd seed in (2^24, 17 * 2^20) (524,288 seeds)
 *      descends strictly below 2^24.
 *   3. Missing-band descent: every odd seed in (17 * 2^20, 23 * 2^20)
 *      (3,145,728 seeds) descends strictly below 2^24, also cross-checking the
 *      first length-12 block endpoint below 2^24.
 */

#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static uint64_t shortcut(uint64_t x)
{
    if ((x & 1U) == 0) {
        return x / 2;
    }
    if (x > (UINT64_MAX - 1) / 3) {
        fputs("overflow before tripling\n", stderr);
        exit(1);
    }
    return (3 * x + 1) / 2;
}

int main(void)
{
    const uint64_t cutoff = UINT64_C(1) << 24;
    const uint64_t band_lo = 17 * (cutoff / 16);
    const uint64_t band_hi = 23 * (cutoff / 16);

    uint64_t base_count = 0;
    for (uint64_t seed = 3; seed < cutoff; seed += 2) {
        uint64_t x = seed;
        do {
            x = shortcut(x);
        } while (x >= seed);
        ++base_count;
    }

    uint64_t gap_count = 0, gap_peak = 0, gap_peak_seed = 0, gap_longest_seed = 0;
    unsigned gap_longest = 0;
    for (uint64_t seed = cutoff + 1; seed < band_lo; seed += 2) {
        uint64_t x = seed;
        unsigned steps = 0;
        do {
            if (x > gap_peak) {
                gap_peak = x;
                gap_peak_seed = seed;
            }
            x = shortcut(x);
            ++steps;
        } while (x >= cutoff);
        if (steps > gap_longest) {
            gap_longest = steps;
            gap_longest_seed = seed;
        }
        ++gap_count;
    }

    uint64_t band_count = 0, band_peak = 0, band_peak_seed = 0, band_longest_seed = 0;
    unsigned band_longest = 0, max_blocks = 0;
    for (uint64_t seed = band_lo + 1; seed < band_hi; seed += 2) {
        uint64_t x = seed;
        unsigned steps = 0;
        do {
            if (x > band_peak) {
                band_peak = x;
                band_peak_seed = seed;
            }
            x = shortcut(x);
            ++steps;
        } while (x >= cutoff);
        if (steps > band_longest) {
            band_longest = steps;
            band_longest_seed = seed;
        }
        while (steps % 12 != 0 || x >= cutoff) {
            x = shortcut(x);
            ++steps;
        }
        if (steps / 12 > max_blocks) {
            max_blocks = steps / 12;
        }
        ++band_count;
    }

    printf("base=%" PRIu64 " gap=%" PRIu64 " gap_peak=%" PRIu64
           " gap_peak_seed=%" PRIu64 " gap_longest=%u gap_longest_seed=%" PRIu64
           " band=%" PRIu64 " peak=%" PRIu64 " peak_seed=%" PRIu64
           " longest=%u longest_seed=%" PRIu64 " max_blocks=%u\n",
           base_count, gap_count, gap_peak, gap_peak_seed,
           gap_longest, gap_longest_seed,
           band_count, band_peak, band_peak_seed,
           band_longest, band_longest_seed, max_blocks);

    return !(base_count == UINT64_C(8388607)
             && gap_count == UINT64_C(524288)
             && band_count == UINT64_C(3145728)
             && band_peak == UINT64_C(153148462601876)
             && band_peak_seed == UINT64_C(19638399)
             && band_longest == 292
             && band_longest_seed == UINT64_C(20638335)
             && max_blocks == 26);
}
