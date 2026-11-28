
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

messages = [
    "Win a free prize now",
    "Claim your reward today",
    "Hello how are you",
    "Let's meet tomorrow",
    "Free money offer",
    "Are you coming to college"
]

labels = [
    "Spam", "Spam", "Normal",
    "Normal", "Spam", "Normal"
]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)

model = MultinomialNB()
model.fit(X, labels)

text = input("Enter a message: ")
test = vectorizer.transform([text])
result = model.predict(test)

print("Message:", text)
print("Classification:", result[0])
