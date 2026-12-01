/* The fourth additive energy of the parity words of b letters, as a polynomial in the tilt.
 *
 * T(x) = x/2 for even x and (3x + 1)/2 for odd x. For a residue i modulo 2^b,
 * a(i) is the number of odd terms among i, T(i), ..., T^(b-1)(i). The program
 * prints the coefficients of
 *
 *     E_b(z) = sum over (i1, i2, i3, i4) in (Z/2^b)^4 with i1 + i2 = i3 + i4 (mod 2^b)
 *              of z^(a(i1) + a(i2) + a(i3) + a(i4)),
 *
 * a polynomial of degree 4b whose coefficients sum to 2^(3b). For each sum j
 * it forms the histogram c_j[k] of a(i1) + a(i2) over the pairs with
 * i1 + i2 = j, and adds the square of that polynomial. Exact, in 64-bit
 * integers: every coefficient is at most 2^(3b) <= 2^48.
 *
 * usage: energy <b>     (1 <= b <= 16)
 * output: one line "b <b>", then lines "<k> <coefficient>" for k = 0, ..., 4b.
 */

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

int main(int argc, char **argv) {
    if (argc != 2) {
        fprintf(stderr, "usage: energy <b>\n");
        return 2;
    }
    const int bits = atoi(argv[1]);
    if (bits < 1 || bits > 16) {
        fprintf(stderr, "b out of range\n");
        return 2;
    }
    const uint32_t size = (uint32_t)1 << bits;
    const uint32_t mask = size - 1;
    uint8_t *odd = malloc(size);
    for (uint32_t i = 0; i < size; i++) {
        uint64_t x = i;
        int count = 0;
        for (int step = 0; step < bits; step++) {
            if (x & 1) {
                x = (3 * x + 1) / 2;
                count++;
            } else {
                x /= 2;
            }
        }
        odd[i] = (uint8_t)count;
    }
    static uint64_t energy[65];
    for (uint32_t j = 0; j < size; j++) {
        uint64_t pairs[33];
        memset(pairs, 0, sizeof pairs);
        for (uint32_t i = 0; i < size; i++) pairs[odd[i] + odd[(j - i) & mask]]++;
        for (int k1 = 0; k1 <= 2 * bits; k1++)
            for (int k2 = 0; k2 <= 2 * bits; k2++) energy[k1 + k2] += pairs[k1] * pairs[k2];
    }
    printf("b %d\n", bits);
    for (int k = 0; k <= 4 * bits; k++) printf("%d %llu\n", k, (unsigned long long)energy[k]);
    free(odd);
    return 0;
}
