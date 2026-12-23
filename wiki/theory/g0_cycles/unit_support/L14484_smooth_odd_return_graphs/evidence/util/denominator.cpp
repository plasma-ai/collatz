// Screen the denominator of the convergent just before the middle digit.
// Input rows give the index, integer square root and square remainder.
#include <cstdint>
#include <iostream>

using U = std::uint64_t;

template<U prime>
struct Denominator {
    static constexpr U power() {
        U m = prime;
        while (m * prime <= (U{1} << 32)) m *= prime;
        return m;
    }

    U older = 0, current = 1;

    void advance(U a) {
        constexpr U m = power();
        U digit = a < (U{1} << 32) ? a : a % m;
        U next = (digit * current + older) % m;
        older = current;
        current = next;
    }

    // A zero residue gives no upper bound.
    U bits() const {
        if (!current) return U{1} << 50;
        U width = 0;
        for (U n = prime - 1; n; n /= 2) ++width;
        U answer = 0;
        for (U n = current; n % prime == 0; n /= prime) answer += width;
        return answer;
    }
};

template<U... primes>
bool screen(U index, U root, U remainder, Denominator<primes>... terms) {
    if (!root || root >= (U{1} << 42) || !remainder || remainder > 2 * root) return false;
    U m = root, previous = 1, d = remainder;
    for (U k = 1; k < (U{1} << 48); ++k) {
        U digit = (root + m) / d;
        U next_m = d * digit - m;
        if (!digit || next_m > root) return false;
        if (next_m == m) {
            U bits = (terms.bits() + ...);
            std::cout << index << ' ' << k << ' ' << bits << '\n';
            return true;
        }
        (terms.advance(digit), ...);
        // The exact positive result is below 2 * root + 1.
        // Unsigned arithmetic computes this recurrence modulo 2^64.
        U next_d = previous + digit * (m - next_m);
        if (!next_d || next_d > 2 * root) return false;
        previous = d;
        d = next_d;
        m = next_m;
    }
    return false;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    U index, root, remainder;
    while (std::cin >> index >> root >> remainder) {
        if (!screen(index, root, remainder,
                    Denominator<2>{}, Denominator<3>{}, Denominator<5>{},
                    Denominator<7>{}, Denominator<11>{}, Denominator<13>{},
                    Denominator<17>{}, Denominator<19>{}, Denominator<23>{},
                    Denominator<29>{}, Denominator<31>{}, Denominator<37>{},
                    Denominator<41>{}, Denominator<43>{}, Denominator<47>{},
                    Denominator<53>{}, Denominator<59>{}, Denominator<61>{},
                    Denominator<67>{})) return 1;
    }
    return std::cin.eof() && std::cout.flush() ? 0 : 1;
}
