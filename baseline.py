"""Week 1: work with small, synthetic quiz scores (0 to 100)."""


def valid_scores(values):
    scores = []
    for value in values:
        if value is not None and 0 <= value <= 100:
            scores.append(value)
    return scores


def mean_score(values):
    scores = valid_scores(values)
    if not scores:
        return None
    return round(sum(scores) / len(scores), 2)


def pass_count(values):
    count = 0
    for score in valid_scores(values):
        if score >= 50:
            count += 1
    return count


def majority_label(values):
    """Predict the most frequent outcome. Break a tie in favour of Pass."""
    scores = valid_scores(values)
    if not scores:
        return None
    if 2 * pass_count(scores) >= len(scores):
        return "Pass"
    return "Fail"


def accuracy(train, test):
    """Return the percentage correct on a separate test set."""
    prediction = majority_label(train)
    scores = valid_scores(test)
    if prediction is None or not scores:
        return None
    correct = 0
    for score in scores:
        actual = "Pass" if score >= 50 else "Fail"
        if prediction == actual:
            correct += 1
    return round(100 * correct / len(scores), 2)


train = [42, 60, None, 75, 80, -1, 30, 90]
test = [35, 50, 68, 44, 95]
cases = [
    (valid_scores, [([0, 100],), ([-1, 101, None],), (train,)],
     [[0, 100], [], [42, 60, 75, 80, 30, 90]]),
    (mean_score, [([None],), ([0, 100],), (train,)], [None, 50, 62.83]),
    (pass_count, [([49, 50],), ([],), (train,)], [1, 0, 4]),
    (majority_label, [([10, 20, 50],), ([49, 50],), (train,)],
     ["Fail", "Pass", "Pass"]),
    (accuracy, [(train, test), ([2, 20], [40, 30]), ([], test)],
     [60.0, 100.0, None]),
]


def demo():
    print("Training scores", train)
    print("Valid scores   ", valid_scores(train))
    print("Mean score     ", mean_score(train))
    print("Prediction     ", majority_label(train))
    print("Test scores    ", test)
    print(f"Test accuracy   {accuracy(train, test):.1f}%")


def run_checks(verbose=False):
    total = passed = 0
    for function, inputs, expected in cases:
        count = 0
        for args, answer in zip(inputs, expected):
            actual = function(*args)
            ok = actual == answer
            count += ok
            if verbose or not ok:
                print(f"{function.__name__}{args} -> {actual} (expected {answer})")
        print(f"{function.__name__:22} {count}/{len(inputs)} passed")
        total += len(inputs)
        passed += count
    print(f"Total                  {passed}/{total} passed")
    if passed != total:
        raise SystemExit(1)


if __name__ == "__main__":
    import sys
    if "--demo" in sys.argv:
        demo()
    else:
        run_checks("--verbose" in sys.argv)
