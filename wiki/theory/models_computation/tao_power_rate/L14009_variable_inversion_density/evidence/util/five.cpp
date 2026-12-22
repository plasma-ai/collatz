// C++17. For every unit residue modulo 729, check that the fivefold sum
// of its 31-position shifts contains a consecutive interval.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using U = std::uint64_t;
using Bits = std::vector<U>;
constexpr U words = (U(1) << 23) / 64;

void advance(Bits &p, Bits &q, const std::vector<U> &moves) {
    q = p; // the minimum was translated to zero
    for (U t : moves) {
        U i = t / 64, r = t % 64;
        if (!t || i >= words) continue;
        if (!r) {
            for (U j = 0; j < words-i; ++j) q[i+j] |= p[j];
        } else {
            q[i] |= p[0] << r;
            for (U j = 1; j < words-i; ++j)
                q[i+j] |= (p[j] << r) | (p[j-1] >> (64-r));
        }
    }
    p.swap(q);
}

U run(const Bits &p) {
    U a = 0, b = 0;
    for (U v : p) {
        a = (v == ~U(0)) ? a + 1 : 0;
        b = std::max(a, b);
    }
    return 64*b;
}

int main() {
    std::vector<std::vector<U>> residues(729);
    for (int i = 0; i < 31; ++i)
    for (int j = 0; j < i; ++j)
    for (int k = 0; k < j; ++k)
    for (int l = 0; l < k; ++l)
    for (int r = 0; r < l; ++r) {
        U n = (U(1)<<i) + (U(3)<<j) + (U(9)<<k) + (U(27)<<l) + (U(81)<<r);
        residues[n % 729].push_back(n / 729);
    }
    Bits p(words), q(words);
    U minimum = 64*words;
    for (int a = 1; a < 729; ++a) if (a % 3) {
        auto &s = residues[a];
        if (s.empty()) throw std::logic_error("missing residue");
        U first = *std::min_element(s.begin(), s.end());
        for (auto &x : s) x -= first;
        std::fill(p.begin(), p.end(), 0);
        p[0] = 1;
        for (int i = 0; i < 5; ++i) {
            advance(p, q, s);
            if (run(p) >= 64*words/2) break; // remaining copies may use zero
        }
        minimum = std::min(minimum, run(p));
    }
    std::cout << "fivefold interval length at least " << minimum << '\n';
    if (minimum < 1025000) throw std::logic_error("interval too short");
}
