
data = [
    ("Sunny", "No"),
    ("Sunny", "No"),
    ("Rainy", "Yes"),
    ("Rainy", "Yes"),
    ("Sunny", "Yes"),
    ("Rainy", "Yes")
]

def predict(weather):
    classes = ["Yes", "No"]
    probabilities = {}

    for c in classes:
        total = sum(1 for x, y in data if y == c)
        count = sum(1 for x, y in data if x == weather and y == c)

        prior = total / len(data)
        likelihood = (count + 1) / (total + 2)

        probabilities[c] = prior * likelihood

    return max(probabilities, key=probabilities.get)

weather = input("Enter weather (Sunny/Rainy): ")
result = predict(weather)

print("Weather:", weather)
print("Prediction:", result)
