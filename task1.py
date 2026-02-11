import random
from datetime import datetime

# ---------------- CONFIG ----------------

WORD_BANK = {
    "Easy": ["java", "chair", "apple"],
    "Medium": ["python", "cloud"],
    "Hard": ["programming", "developer"]
}

ATTEMPTS_BY_LEVEL = {
    "Easy": 8,
    "Medium": 7,
    "Hard": 6
}

RESULT_FILE = "hangman_results.txt"

# ---------------- CORE FUNCTIONS ----------------

def choose_level():
    print("\nChoose Level:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("Enter level (1/2/3): ")

    if choice == "1":
        return "Easy"
    elif choice == "2":
        return "Medium"
    elif choice == "3":
        return "Hard"
    else:
        print("Invalid choice. Default level = Easy")
        return "Easy"


def get_random_word(level):
    return random.choice(WORD_BANK[level])


def build_display_word(word, guessed_letters):
    display = ""
    for ch in word:
        if ch in guessed_letters:
            display += ch
        else:
            display += "_"
    return display


def print_game_status(player, level, display_word, attempts, score, guessed_letters):
    print("\n---------------------------------")
    print("Player :", player)
    print("Level  :", level)
    print("Word   :", " ".join(display_word))
    print("Attempts left :", attempts)
    print("Score  :", score)
    print("Guessed letters :", " ".join(sorted(guessed_letters)))
    print("---------------------------------")


def save_result(player, level, word, result, score, total_attempts, wrong_attempts):
    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(RESULT_FILE, "a") as f:
        f.write(
            f"{time_now},{player},{level},{word},{result},{score},{total_attempts},{wrong_attempts}\n"
        )


def update_best_score(player, total_score):
    best_file = "best_score.txt"

    try:
        with open(best_file, "r") as f:
            old = int(f.read().strip())
    except:
        old = 0

    if total_score > old:
        with open(best_file, "w") as f:
            f.write(str(total_score))
        print("🏆 New best score created!")


# ---------------- GAME ENGINE ----------------

def play_game(player):

    level = choose_level()
    word = get_random_word(level)

    attempts = ATTEMPTS_BY_LEVEL[level]
    guessed_letters = set()

    score = 0
    total_attempts = 0
    wrong_attempts = 0

    while attempts > 0:

        display_word = build_display_word(word, guessed_letters)

        print_game_status(
            player,
            level,
            display_word,
            attempts,
            score,
            guessed_letters
        )

        if "_" not in display_word:
            print(f"\n🎉 Congratulations {player}! You guessed the word: {word}")
            score += 10

            save_result(
                player, level, word, "Win",
                score, total_attempts, wrong_attempts
            )
            return score

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Please enter only one alphabet.")
            continue

        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue

        total_attempts += 1
        guessed_letters.add(guess)

        if guess in word:
            print("✅ Correct guess!")
            score += 2
        else:
            print("❌ Wrong guess!")
            attempts -= 1
            wrong_attempts += 1
            score -= 1

    print(f"\n💀 Game Over {player}! The word was: {word}")

    save_result(
        player, level, word, "Lose",
        score, total_attempts, wrong_attempts
    )

    return score


# ---------------- MAIN APPLICATION ----------------

def main():

    print("🎮 Welcome to Hangman Game (Big Project Version)")

    player = input("Enter your name: ")

    total_score = 0
    games_played = 0

    while True:

        games_played += 1
        total_score += play_game(player)

        print("\nGames played :", games_played)
        print("Total score  :", total_score)

        choice = input("\nDo you want to play again? (y/n): ").lower()

        if choice != "y":
            print(f"\nThanks for playing, {player}!")
            print("Final score :", total_score)

            update_best_score(player, total_score)
            break


# ---------------- START ----------------

if __name__ == "__main__":
    main()
