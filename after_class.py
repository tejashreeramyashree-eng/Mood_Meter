
LEXICON = {
    "good": 2,
    "great": 3,
    "amazing": 3,
    "delicious": 3,
    "fresh": 2,
    "tasty": 2,
    "clean": 2,
    "friendly": 2,
    "excellent": 3,
    "nice": 2,
    "affordable": 2,
    "fast": 1,
    "bad": -2,
    "terrible": -3,
    "awful": -3,
    "cold": -1,
    "expensive": -2,
    "slow": -1,
    "dirty": -3,
    "disappointed": -2,
    "bland": -2,
    "unfriendly": -2,
    "stale": -2,
    "overpriced": -3
}

NEGATIONS = {"not", "no", "never", "hardly", "wasn't"}

INTENSIFIERS = {
    "very": 2,
    "really": 2,
    "so": 2,
    "extremely": 3
}

PUNCTUATION = ".,!?:;\"'()"


def clean_word(word):
    return word.lower().strip(PUNCTUATION)


def is_negation(word):
    return word in NEGATIONS


def analyse(comment):
    pairs = []
    negate_for = 0
    boost = 1

    for original in comment.split():
        word = clean_word(original)
        points = 0

        if word in INTENSIFIERS:
            boost = INTENSIFIERS[word]

        elif word in LEXICON:
            points = LEXICON[word] * boost

            if negate_for > 0:
                points = -points

            boost = 1

        if is_negation(word):
            negate_for = 3
        else:
            negate_for = max(0, negate_for - 1)

        pairs.append((original, points))

    return pairs


def mood_score(comment):
    return sum(points for word, points in analyse(comment))


def classify(comment):
    score = mood_score(comment)

    if score >= 1:
        return "POSITIVE"
    elif score <= -1:
        return "NEGATIVE"
    else:
        return "NEUTRAL"


TEST_COMMENTS = [
    ("The food is delicious and fresh", "POSITIVE"),
    ("The canteen is dirty and terrible", "NEGATIVE"),
    ("The service is really good", "POSITIVE"),
    ("The food is not tasty", "NEGATIVE"),
    ("The prices are expensive", "NEGATIVE"),
    ("I bought a sandwich today", "NEUTRAL"),
    ("The food is very amazing", "POSITIVE"),
    ("The food is not bad", "POSITIVE")
]


def run_tests():
    correct = 0

    for comment, expected in TEST_COMMENTS:
        result = classify(comment)
        mark = "OK" if result == expected else "XX"

        if result == expected:
            correct += 1

        print(f"{mark} | {result} | Score: {mood_score(comment)}")
        print(comment)

    print(f"\nAccuracy: {correct}/{len(TEST_COMMENTS)}")


if __name__ == "__main__":
    run_tests()

    print("\n===================================")
    print("        CANTEEN COMMENT BOX")
    print("===================================")
    print("Welcome! Share your canteen feedback.")
    print("Type 'quit' to exit.\n")

    while True:
        comment = input("Enter your comment: ")

        if comment.strip().lower() == "quit":
            print("\nThank you for your feedback!")
            break

        elif comment.strip() == "":
            print("Please enter a comment.")

        else:
            scored = [
                (word, points)
                for word, points in analyse(comment)
                if points != 0
            ]

            print("\n------ FEEDBACK RESULT ------")
            print("Mood:", classify(comment))
            print("Mood score:", mood_score(comment))
            print("Important words:", scored)

            if classify(comment) == "POSITIVE":
                print("Thank you! We are glad you enjoyed the canteen!")

            elif classify(comment) == "NEGATIVE":
                print("We are sorry! We will use your feedback to improve.")

            else:
                print("Thank you for sharing your feedback!")

            print("-----------------------------\n")
