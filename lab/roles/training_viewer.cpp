// Harmless classroom program. Only a fixed relative input file, no writes.
#include <array>
#include <fstream>
#include <iostream>
#include <string_view>

int main(int argc, char** argv) {
    if (argc != 2) return 64;
    const std::string_view mode(argv[1]);
    if (mode == "--about") {
        std::cout << "TrainingViewer TRAINING_CASE_42\n";
        return 0;
    }
    if (mode != "--training-review") return 64;
    std::ifstream input("lesson.txt", std::ios::binary);
    if (!input) {
        std::cout << "open_failed\n";
        return 2;
    }
    std::array<char, 128> buffer{};
    input.read(buffer.data(), static_cast<std::streamsize>(buffer.size()));
    if (input.bad() || (input.fail() && !input.eof())) return 3;
    std::cout << "bytes_read=" << input.gcount() << '\n';
    return 0;
}
