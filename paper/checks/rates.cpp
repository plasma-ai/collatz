// Integer masses and cyclic correlations for the ternary estimate in Theorem E.
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using Word = std::uint64_t;
using Wide = __uint128_t;
using Row = std::vector<Wide>;
using Table = std::vector<Word>;

constexpr Wide scale = Wide(100000000) * 1000000000000000;
constexpr Word denominator = 1000000000000000;
constexpr Word success = 630929753571457;
constexpr Word failure = 369070246428542;

std::string digits(Wide x) {
    if (x < 10) return std::to_string(Word(x));
    return digits(x / 10) + char('0' + x % 10);
}

// At the last depth keep only the residue 2 row, but count all mass.
Row lower_row(int depth) {
    Row previous{scale};
    for (int d = 1; d <= depth; ++d) {
        const int n = int(previous.size());
        const int modulus = 3 * n;
        Row current(d == depth ? n : modulus);
        Wide total = 0;
        for (int i = 0; i < n; ++i) {
            Wide weight = previous[i] * success / denominator;
            int z = 1 + 3 * i;
            for (int g = 1; g <= 64 && weight; ++g) {
                z = (z + (z % 2) * modulus) / 2;
                total += weight;
                if (d < depth) current[z] += weight;
                else if (z % 3 == 2) current[z / 3] += weight;
                weight = weight * failure / denominator;
            }
        }
        if (total > scale) throw std::runtime_error("mass overflow");
        if (d == depth) std::cout << digits(scale - total) << ' ';
        previous.swap(current);
    }
    return previous;
}

Word product(Word x, Word y, Word p) {
    return Wide(x) * y % p;
}

Word power(Word x, Word a, Word p) {
    Word result = 1;
    while (a) {
        if (a % 2) result = product(result, x, p);
        a /= 2;
        x = product(x, x, p);
    }
    return result;
}

// In-place, positive powers of root. Reversing the trits puts the
// three smaller transforms next to one another at every stage.
void transform(Table& x, Word p, Word root) {
    const int n = int(x.size());
    int j = 0;
    for (int i = 0; i < n - 1; ++i) {
        if (i < j) std::swap(x[i], x[j]);
        int place = n / 3;
        while (j >= 2 * place) {
            j -= 2 * place;
            place /= 3;
        }
        j += place;
    }

    const Word rho = power(root, n / 3, p);
    for (int m = 1; m < n; m *= 3) {
        const Word step = power(root, n / (3 * m), p);
        for (int start = 0; start < n; start += 3 * m) {
            Word w = 1;
            for (int k = start; k < start + m; ++k) {
                const Word a = x[k];
                const Word b = product(x[k + m], w, p);
                const Word c = product(x[k + 2 * m], product(w, w, p), p);
                const Word t = product(b + p - c, rho, p);
                // rho^2 = -1-rho. Each expression lies in [0,3p).
                x[k] = (a + b + c) % p;
                x[k + m] = (a + p - c + t) % p;
                x[k + 2 * m] = (a + 2 * p - b - t) % p;
                w = product(w, step, p);
            }
        }
    }
}

void correlation(const Row& a, Word p, Word root, const std::string& path) {
    const int n = int(a.size());
    const int d = n / 3;
    if (p < 2 || p >= (Word(1) << 62) || root >= p ||
        power(root, n, p) != 1 || std::gcd(power(root, d, p) + p - 1, p) != 1)
        throw std::runtime_error("bad transform root");

    Table x(n);
    for (int k = 0; k < n; ++k) x[k] = a[k] % p;
    transform(x, p, root);
    x[0] = product(x[0], x[0], p);
    for (int k = 1; k <= n / 2; ++k)
        x[k] = x[n - k] = product(x[k], x[n - k], p);
    transform(x, p, power(root, n - 1, p));

    // Since p = 1 (mod n), the inverse is -(p-1)/n modulo p.
    if (p % n != 1) throw std::runtime_error("bad transform length");
    const Word inverse = p - (p - 1) / n;
    for (Word& entry : x) entry = product(entry, inverse, p);
    for (int k = 1; k <= n / 2; ++k)
        if (x[k] != x[n - k]) throw std::runtime_error("asymmetric correlation");

    for (int h : {0, 1, d / 3 + 5, d, 2 * d}) {
        Word sum = 0;
        for (int i = 0; i < n; ++i) {
            const Word left = a[i] % p;
            const Word right = a[(i + h) % n] % p;
            sum = (sum + product(left, right, p)) % p;
        }
        if (sum != x[h]) throw std::runtime_error("direct correlation mismatch");
    }

    std::ofstream out;
    out.exceptions(std::ios::badbit | std::ios::failbit);
    out.open(path, std::ios::binary);
    for (int h = 0; h <= d / 2; ++h) {
        const Word triple[] = {x[h], x[h + d], x[h + 2 * d]};
        out.write(reinterpret_cast<const char*>(triple), sizeof(triple));
    }
    out.close();
}

int main(int argc, char** argv) {
    if (argc != 8) return 1;
    const int depth = std::stoi(argv[1]);
    if (depth != 7 && depth != 16) return 1;
    const Row a = lower_row(depth);
    const Wide mass = std::accumulate(a.begin(), a.end(), Wide(0));
    std::cout << digits(mass) << std::endl;
    for (int i = 0; i < 3; ++i)
        correlation(a, std::stoull(argv[2 + 2 * i]), std::stoull(argv[3 + 2 * i]),
                    std::to_string(i) + ".bin");
}
