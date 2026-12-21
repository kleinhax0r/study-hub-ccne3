#include <iostream>
#include <vector>
#include <numeric>
#include <string>

std::string grade(double avg) {
    if (avg >= 90) return "A";
    if (avg >= 80) return "B";
    if (avg >= 70) return "C";
    if (avg >= 60) return "D";
    return "F";
}

int main() {
    std::vector<double> scores{88.5, 92.0, 76.5, 95.0, 61.0};

    double sum = std::accumulate(scores.begin(), scores.end(), 0.0);
    double avg = sum / scores.size();

    std::cout << "Scores :";
    for (double s : scores) {
        std::cout << ' ' << s;
    }
    std::cout << "\nAverage: " << avg << " -> Grade " << grade(avg) << '\n';
    return 0;
}
