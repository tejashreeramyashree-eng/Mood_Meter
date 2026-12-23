"""
Review Mood Meter - NLP Activity 2 (student starter)
Fill in every TODO. Run the file after each step to check your work.
"""

# Step 1: Sentiment lexicon (word -> points). TODO: add the 8 words from the instructions.
LEXICON = {
    "good": 2, "great": 3, "amazing": 3, "love": 3, "fast": 1, "worth": 2,
    "bad": -2, "terrible": -3, "slow": -1, "broke": -2, "disappointed": -2,
}

NEGATIONS = {"not", "no", "never", "hardly"}
INTENSIFIERS = {"very": 2, "really": 2, "so": 2, "extremely": 3}

USE_BUT_RULE = False          # used in the "Break it" step
USE_NEGATION_WINDOW = False   # used in the "Break it" step
NEGATION_WINDOW = 3

PUNCTUATION = ".,!?:;\"'()"


# Step 2
def clean_word(word):
    # TODO: return the word in lowercase with PUNCTUATION stripped from both ends
    return word


def is_negation(word):
    # TODO: return True if word is in NEGATIONS or ends with "n't"
    return False


# Step 3
def analyse(review):
    """Return a list of (original_word, points) pairs."""
    pairs = []
    negate_for = 0     # how many more words the last negation still covers
    boost = 1          # multiplier set by an intensifier like "very"
    but_weight = 1     # becomes 2 after "but" when USE_BUT_RULE is on

    for original in review.split():
        word = clean_word(original)
        points = 0

        # TODO A: if word is a negation:
        #         set negate_for to NEGATION_WINDOW if USE_NEGATION_WINDOW else 999,
        #         append (original, 0) to pairs, then `continue`

        # TODO B: if word == "but" and USE_BUT_RULE: set but_weight = 2
        #         elif word is in INTENSIFIERS: set boost to its value
        #         elif word is in LEXICON:
        #             points = LEXICON[word] * boost * but_weight
        #             if negate_for > 0: flip the sign of points
        #             reset negate_for to 0 and boost to 1

        negate_for = max(0, negate_for - 1)
        pairs.append((original, points))
    return pairs


# Step 4
def mood_score(review):
    # TODO: return the sum of the points in analyse(review)
    return 0


def classify(review):
    # TODO: score >= 1 -> "POSITIVE", score <= -1 -> "NEGATIVE", otherwise "NEUTRAL"
    return "NEUTRAL"


# Step 5: Test data (already done for you)
TEST_REVIEWS = [
    ("Amazing phone, I love the camera", "POSITIVE"),
    ("Terrible battery and very slow charging", "NEGATIVE"),
    ("The delivery was fast and the packing was good", "POSITIVE"),
    ("This is not good at all", "NEGATIVE"),
    ("Not bad for the price", "POSITIVE"),
    ("It arrived on Tuesday in a blue box", "NEUTRAL"),
    ("The screen is great but the battery life is terrible", "NEGATIVE"),
    ("Great, it broke on day one", "NEGATIVE"),
    ("I never thought it would be this good, totally worth it", "POSITIVE"),
    ("Really disappointed, the strap broke in a week", "NEGATIVE")
]


def run_tests():
    correct = 0
    for review, expected in TEST_REVIEWS:
        result = classify(review)
        mark = "OK" if result == expected else "XX"
        correct += result == expected
        print(f"{mark}  {result:<8}  score={mood_score(review):>3}  {review}")
    print(f"\nAccuracy: {correct}/{len(TEST_REVIEWS)}")


# Step 6: Live checker (already done for you)
if __name__ == "__main__":
    run_tests()
    print("\nType a review to check it, or 'quit' to stop.")
    while True:
        review = input("\n> ")
        if review.strip().lower() == "quit":
            break
        scored = [(w, p) for w, p in analyse(review) if p != 0]
        print(f"{classify(review)} | score: {mood_score(review)} | words: {scored}")
