import sys

if __name__ == "__main__":
    args = sys.argv
    print("=== Player Score Analytics ===")
    if len(args) == 1:
        print(
            "No scores provided. Usage: python3 "
            "ft_score_analytics.py <score1> <score2> ..."
        )
    else:
        scores: list[int] = []
        for arg in args[1:]:
            try:
                scores.append(int(arg))
            except ValueError:
                print(f"Invalid parameter: '{arg}'")
        if not scores:
            print(
                "No scores provided. Usage: python3 "
                "ft_score_analytics.py <score1> <score2> ..."
            )
        else:
            total = sum(scores)
            count = len(scores)
            print(f"Scores processed: {scores}")
            print(f"Total players: {count}")
            print(f"Total score: {total}")
            print(f"Average score: {total / count:.1f}")
            print(f"High score: {max(scores)}")
            print(f"Low score: {min(scores)}")
            print(f"Score range: {max(scores) - min(scores)}")
