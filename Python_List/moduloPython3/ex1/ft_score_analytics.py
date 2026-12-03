import sys


def ft_score_analytics() -> None:
    scores = []

    print("=== Player Score Analytics ===")

    if len(sys.argv) == 1:
        print(
            "No scores provided. Usage: "
            "python3 ft_score_analytics.py <score1> <score2>"
        )
        return

    for argument in sys.argv[1:]:
        try:
            score = int(argument)
            scores.append(score)
        except ValueError:
            print(f"Invalid paramenter: '{argument}'")

    if len(scores) == 0:
        print(
            "No scores provided. Usage: "
            "python3 ft_score_analytics.py <score1> <score2>"
        )
        return

    total = sum(scores)
    average = total / len(scores)
    high = max(scores)
    low = min(scores)

    print(f"Scores processed: {scores}")
    print(f"Total players: {len(scores)}")
    print(f"Total score: {total}")
    print(f"Average score: {average}")
    print(f"High score: {high}")
    print(f"Low score: {low}")
    print(f"Score range: {high - low}")


if __name__ == "__main__":
    ft_score_analytics()
