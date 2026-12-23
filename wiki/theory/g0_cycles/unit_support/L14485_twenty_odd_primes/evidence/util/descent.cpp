// Extend the finite descent test by one octave.
#include <cstdint>
#include <cstdlib>
#include <iostream>

using U = std::uint64_t;

constexpr U stride = 1 << 11;
U multiplier[stride], image[stride];
U covered = 0, tested = 0, skipped = 0, fallbacks = 0;

void check_row(U width, U r, U p, U v, U first, U depth) {
    U modulus = U{1} << width;
    if (p < modulus && v <= r) {
        covered += first;
        return;
    }
    if (width < depth) {
        for (U b : {0u, 1u}) {
            U z = v + p * b;
            U factor = z % 2 ? 3 : 1;
            check_row(width + 1, r + b * modulus, p * factor,
                      (factor * z + z % 2) / 2, first / 2, depth);
        }
        return;
    }

    for (U q = first; q < 2 * first; ++q) {
        U x = modulus * q + r;
        if (x % 3 == 2) {
            ++skipped;
            continue;
        }
        ++tested;
        U y = p * q + v;
        for (int step = 0; step < 128 && y >= x; ++step) {
            if (y >= (U{1} << 57)) break;
            U lo = y % stride;
            y = multiplier[lo] * (y / stride) + image[lo];
        }
        if (y >= x) {
            ++fallbacks;
            std::cout << x << '\n';
        }
    }
}

int main(int argc, char** argv) {
    if (argc != 2) return 1;
    int height = std::atoi(argv[1]);
    if (height != 21 && height != 39) return 1;
    for (U r = 0; r < stride; ++r) {
        U v = r, p = 1;
        for (int i = 0; i < 11; ++i) {
            if (v % 2) {
                v = 3 * v + 1;
                p *= 3;
            }
            v /= 2;
        }
        multiplier[r] = p;
        image[r] = v;
    }
    U depth = height == 39 ? 30 : 14;
    U count = U{1} << height;
    check_row(0, 0, 1, 0, count, depth);
    std::cout << covered << ' ' << tested << ' ' << skipped << ' ' << fallbacks << '\n';
    return std::cout.flush() ? 0 : 1;
}
