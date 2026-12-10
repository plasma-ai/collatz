// Exhaustive first-arrival floor census below 2^25 for the six odd endpoints
// {7, 19, 41, 1063, 3077, 4541} under the odd map U(x) = oddpart(3x + 1).
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <utility>
#include <vector>

using Height = std::uint64_t;
constexpr Height limit = Height{1} << 25;  // exclusive
constexpr std::array<Height, 6> endpoints{7, 19, 41, 1063, 3077, 4541};

struct Hit {
    std::uint16_t k = 0;
    std::uint16_t n = 0;
};

struct Cell {
    Height count = 0;
    Height first_source = 0;
};

void scan(Height y) {
    std::vector<Hit> hits(limit / 2);
    std::map<std::pair<unsigned, unsigned>, Cell> cells;
    for (Height x = y + 2; x < limit; x += 2) {
        Height z = x;
        unsigned k = 0;
        unsigned n = 0;
        do {
            if (z > (std::numeric_limits<Height>::max() - 1) / 3)
                throw std::overflow_error("odd step overflow");
            Height v = 3 * z + 1;
            unsigned a = static_cast<unsigned>(__builtin_ctzll(v));
            z = v >> a;
            ++k;
            n += a;
            if (k > 100000)
                throw std::runtime_error("first descent unresolved");
        } while (z >= x);
        if (z < y || (z != y && hits[z / 2].k == 0)) continue;
        k += hits[z / 2].k;
        n += hits[z / 2].n;
        if (n > std::numeric_limits<std::uint16_t>::max())
            throw std::overflow_error("first arrival exceeds table range");
        hits[x / 2] = {static_cast<std::uint16_t>(k), static_cast<std::uint16_t>(n)};
        Cell &cell = cells[{k, n}];
        if (cell.count == 0) cell.first_source = x;
        ++cell.count;
    }
    for (const auto &entry : cells)
        std::cout << y << '\t' << entry.first.first << '\t' << entry.first.second
                  << '\t' << entry.second.count << '\t' << entry.second.first_source << '\n';
}

int main() {
    std::cout << "y\tk\tn\tcount\tfirst_source\n";
    for (Height y : endpoints) scan(y);
    return 0;
}
