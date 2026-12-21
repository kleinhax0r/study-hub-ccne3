// Grade calculator in C#
double[] scores = { 88.5, 92.0, 76.5, 95.0, 61.0 };

string Grade(double avg)
{
    if (avg >= 90) return "A";
    if (avg >= 80) return "B";
    if (avg >= 70) return "C";
    if (avg >= 60) return "D";
    return "F";
}

double avg = scores.Average();
Console.WriteLine($"Scores : {string.Join(" ", scores)}");
Console.WriteLine($"Average: {avg:F2} -> Grade {Grade(avg)}");
