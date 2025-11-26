def main():
    scores = input("Enter scores separated by spaces: ")
    scores_list = list(map(float, scores.split()))

    total = sum(scores_list)
    average = total / len(scores_list)
    maximum = max(scores_list)
    minimum = min(scores_list)

    print("\n--- Final Output After Merging Branches ---")
    print(f"Sum of scores: {total}")
    print(f"Average of scores: {average}")
    print(f"Maximum score: {maximum}")
    print(f"Minimum score: {minimum}")

if __name__ == "__main__":
    main()
