// Exact finite coefficient census. All potentially large products use 128 bits.
#include <cstdint>
#include <fstream>
#include <iostream>

using Integer = int64_t;
using Wide = __int128_t;
Integer powers[40];

Wide floor_div(Wide a, Wide b) {
    Wide quotient = a / b;
    return quotient - (a % b < 0);
}

bool literal(Integer carry, int length, int total) {
    if (carry <= 0 || !(carry & 1)) return false;
    Integer remainder = carry - powers[length - 1];
    int used = 0;
    for (int i = 1; i < length; ++i) {
        if (remainder <= 0) return false;
        int valuation = __builtin_ctzll(remainder);
        if (valuation < 1) return false;
        used += valuation;
        if (used > total - (length - i)) return false;
        remainder = (remainder >> valuation) - powers[length - 1 - i];
    }
    return remainder == 0 && used < total;
}

int main(int argc, char** argv) {
    if (argc != 3) return 2;
    std::ifstream input(argv[1]);
    std::ofstream output(argv[2]);
    if (!input || !output) return 2;
    powers[0] = 1;
    for (int i = 1; i < 40; ++i) powers[i] = powers[i - 1] * 3;
    output << "j,c0,qnum,qexp\n";
    Integer c0, numerator, denominator, tested[8] = {}, hits[8] = {};
    int j;
    while (input >> j >> c0 >> numerator >> denominator) {
        if (j < 1 || j > 7 || numerator <= 0 || denominator <= 0) return 2;
        for (int c = 0; c <= 10; ++c) {
            Integer lower = Integer(-floor_div(
                -Wide(powers[c]) * (Wide(c0) * denominator - Wide(181248) * numerator),
                Wide(denominator) * 6487));
            Integer upper = (powers[c] * c0 - 1) / 6487;
            Integer residue = 0;
            while ((powers[c] * c0 - 6487 * residue) % 59) ++residue;
            Integer a = lower + ((residue - lower) % 59 + 59) % 59;
            for (; a <= upper; a += 59) {
                if (c && a % 3 == 0) continue;
                ++tested[j];
                Wide image = (Wide(1) << (3 * j)) * c0
                    + Wide(powers[10 - c]) * ((Wide(1) << (3 * j)) - powers[2 * j]) * a;
                if (image > INT64_MAX || image < 1) continue;
                if (literal(Integer(image), 2 * j + 10, 3 * j + 16)) {
                    ++hits[j];
                    output << j << ',' << c0 << ',' << a << ',' << c << '\n';
                }
            }
        }
    }
    if (!input.eof() || !output) return 2;
    for (j = 1; j <= 7; ++j) {
        std::cout << j << ' ' << tested[j] << ' ' << hits[j] << '\n';
    }
}
