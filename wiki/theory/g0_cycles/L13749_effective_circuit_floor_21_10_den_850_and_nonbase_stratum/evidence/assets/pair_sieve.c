/* High 24-bit window screen for the minimum 2-adic residue of two consecutive
   odd runs at cutoff h (L13510(a)). Every screened (d, gap) pair is verified
   at its exact full modulus by evidence/main.py. */
#include <inttypes.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static uint32_t window24(const uint32_t *limbs, unsigned bit) {
    unsigned pos = bit / 32;
    uint64_t wide = ((uint64_t)limbs[pos + 1] << 32) | limbs[pos];
    return (uint32_t)((wide >> (bit % 32)) & UINT32_C(0xffffff));
}

int main(int argc, char **argv) {
    if (argc != 2) return 2;
    unsigned h = (unsigned)strtoul(argv[1], NULL, 10);
    if (!h || h > 20000) return 2;
    unsigned words = (2 * h + 25 + 31) / 32 + 1;
    uint32_t *inv = calloc(words, sizeof(*inv));
    if (!inv) return 2;
    inv[0] = 1;
    uint64_t tested = 0;
    for (unsigned d = 1; d <= h; ++d) {
        /* Update inv = 3^(-d) mod 2^(32*words), verifying 3 * new == old. */
        uint32_t carry = 0;
        for (unsigned j = 0; j < words; ++j) {
            uint32_t old = inv[j];
            inv[j] = (old - carry) * UINT32_C(0xaaaaaaab);
            uint64_t col = (uint64_t)3 * inv[j] + carry;
            if ((uint32_t)col != old) {
                free(inv);
                return 3;
            }
            carry = (uint32_t)(col >> 32);
        }
        unsigned bit = h + 1 - d;
        uint32_t low = window24(inv, bit);
        for (unsigned gap = 1; gap <= h + d; ++gap) {
            uint32_t diff = (window24(inv, bit + gap) - low) & UINT32_C(0xffffff);
            if (diff <= 1) printf("check %u %u\n", d, gap);
            ++tested;
        }
    }
    printf("total %" PRIu64 "\n", tested);
    free(inv);
    return 0;
}
