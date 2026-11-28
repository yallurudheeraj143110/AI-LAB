
import math
from collections import Counter

data = [
    [1, 2, "A"],
    [2, 3, "A"],
    [3, 3, "A"],
    [6, 7, "B"],
    [7, 8, "B"],
    [8, 8, "B"]
]

def distance(p1, p2):
    return math.sqrt(
        (p1[0] - p2[0]) ** 2 +
        (p1[1] - p2[1]) ** 2
    )

def knn(test, k):
    distances = []

    for point in data:
        d = distance(test, point)
        distances.append((d, point[2]))

    distances.sort()

    nearest = [label for d, label in distances[:k]]
    result = Counter(nearest).most_common(1)

    return result[0][0]

x = float(input("Enter X value: "))
y = float(input("Enter Y value: "))

prediction = knn([x, y], 3)

print("Predicted Class:", prediction)
