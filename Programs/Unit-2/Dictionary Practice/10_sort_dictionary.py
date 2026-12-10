"""Sort dictionary entries by key and by value."""


def main():
    scores = {"Python": 88, "DBMS": 84, "Linux": 91, "Math": 79}

    by_subject = dict(sorted(scores.items()))
    by_score = sorted(scores.items(), key=lambda item: item[1], reverse=True)

    print("Sorted by subject:", by_subject)
    print("Ranked by score:", by_score)


if __name__ == "__main__":
    main()
