import random
import re
from collections import Counter

LOW = 1
HIGH = 100
MAX_ATTEMPTS = 10
START_SCORE = 100
PENALTY_PER_EXTRA_GUESS = 10
DEFAULT_FILE = "sample.txt"
TOP_N = 10

STOP_WORDS = {
    "the", "and", "a", "an", "of", "to", "in", "is", "it", "that", "was",
    "for", "on", "with", "as", "at", "by", "he", "she", "i", "you", "his",
    "her", "they", "be", "this", "had", "have", "but", "not", "or", "from",
}


def ask_whole_number(prompt, low, high):
    while True:
        text = input(prompt).strip()
        if not text:
            print(f"  Nothing entered. Type a whole number from {low} to {high}.")
            continue
        try:
            value = int(text)
        except ValueError:
            print(f"  '{text}' is not a whole number.")
            continue
        if not low <= value <= high:
            print(f"  Out of range. Pick a number from {low} to {high}.")
            continue
        return value


def ask_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please answer y or n.")


def score_for(attempts_used):
    return max(0, START_SCORE - PENALTY_PER_EXTRA_GUESS * (attempts_used - 1))


def play_round():
    secret = random.randint(LOW, HIGH)
    print(f"\nI'm thinking of a number from {LOW} to {HIGH}.")
    print(f"You have {MAX_ATTEMPTS} attempts.")
    attempts_used = 0
    while attempts_used < MAX_ATTEMPTS:
        remaining = MAX_ATTEMPTS - attempts_used
        guess = ask_whole_number(f"Guess ({remaining} left): ", LOW, HIGH)
        attempts_used += 1
        if guess < secret:
            print("  Too low.")
        elif guess > secret:
            print("  Too high.")
        else:
            score = score_for(attempts_used)
            print(f"  Correct! You got it in {attempts_used} attempt(s).")
            print(f"  Score: {score}")
            return score
    print(f"  Out of attempts. The number was {secret}. Score: 0")
    return 0


def play_game():
    best = None
    while True:
        score = play_round()
        if best is None or score > best:
            best = score
        print(f"  Best score this session: {best}")
        if not ask_yes_no("Play again? (y/n): "):
            break


def load_words(path):
    with open(path, encoding="utf-8") as handle:
        text = handle.read().lower()
    found = re.findall(r"[a-z']+", text)
    return [word.strip("'") for word in found if word.strip("'")]


def print_report(words, skip_common):
    total = len(words)
    unique = len(set(words))
    counted = [w for w in words if w not in STOP_WORDS] if skip_common else words
    counts = Counter(counted)
    print(f"\nTotal words : {total}")
    print(f"Unique words: {unique}")
    print(f"\nTop {min(TOP_N, len(counts))} words" + (" (common words skipped)" if skip_common else ""))
    print(f"{'Rank':<6}{'Word':<18}{'Count':>6}")
    print("-" * 30)
    for rank, (word, n) in enumerate(counts.most_common(TOP_N), start=1):
        print(f"{rank:<6}{word:<18}{n:>6}")


def count_words_menu():
    path = input(f"\nFile to analyse [{DEFAULT_FILE}]: ").strip() or DEFAULT_FILE
    try:
        words = load_words(path)
    except FileNotFoundError:
        print(f"  Could not find '{path}'. Check the name and the folder.")
        return
    except UnicodeDecodeError:
        print(f"  '{path}' is not a UTF-8 text file.")
        return
    except OSError as error:
        print(f"  Could not read '{path}': {error.strerror}")
        return
    if not words:
        print(f"  '{path}' has no words to count.")
        return
    skip_common = ask_yes_no("Skip common words like 'the' and 'and'? (y/n): ")
    print_report(words, skip_common)


def main():
    while True:
        print("\n===== Game & Word Counter =====")
        print("  1) Play the number guessing game")
        print("  2) Count words in a file")
        print("  3) Quit")
        choice = input("Your choice: ").strip()
        if choice == "1":
            play_game()
        elif choice == "2":
            count_words_menu()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("  Please pick 1, 2 or 3.")


if __name__ == "__main__":
    main()
