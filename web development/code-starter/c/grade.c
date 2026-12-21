#include <stdio.h>

const char *grade(double avg) {
    if (avg >= 90) return "A";
    if (avg >= 80) return "B";
    if (avg >= 70) return "C";
    if (avg >= 60) return "D";
    return "F";
}

int main(void) {
    double scores[] = {88.5, 92.0, 76.5, 95.0, 61.0};
    int n = (int)(sizeof(scores) / sizeof(scores[0]));

    double sum = 0.0;
    for (int i = 0; i < n; i++) {
        sum += scores[i];
    }
    double avg = sum / n;

    printf("Scores :");
    for (int i = 0; i < n; i++) {
        printf(" %.1f", scores[i]);
    }
    printf("\nAverage: %.2f -> Grade %s\n", avg, grade(avg));
    return 0;
}
