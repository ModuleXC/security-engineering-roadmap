// Own benign sample: deterministic integer reduction on a bounded span.
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <span>
#include <stdexcept>

std::int64_t reduce(std::span<const std::int32_t> values) {
    std::int64_t total = 0;
    // Course fixture: each input is at most 4096 elements of int32_t.
    if (values.size() > 4096) throw std::length_error("training input too large");
    for (std::int32_t value : values) total += value;
    return total;
}

int main() {
    const std::array<std::int32_t, 4> ordinary{3, -1, 10, 2};
    const std::array<std::int32_t, 2> edge{std::numeric_limits<std::int32_t>::max(),
                                          std::numeric_limits<std::int32_t>::max()};
    const std::array<std::int32_t, 0> empty{};
    const auto a = reduce(ordinary), b = reduce(edge), c = reduce(empty);
    std::cout << a << " " << b << " " << c << "\n";
    return a == 14 && b == 4294967294LL && c == 0 ? 0 : 1;
}
