import random
import time

sentences = [
    "I love drinking tea on the morning ferry",
    "The cat fell asleep on the keyboard",
    "I walked along the coast on my way home today",
]

# Each pass through this loop is one round of the game.
while True:
    target_sentence = random.choice(sentences)
    print("\nType this sentence:", target_sentence)
    input("Press Enter when you're ready...")

    print("Go!")
    # The timer starts after the player is ready.
    # Subtract the start time from the end time to get the seconds spent typing.
    start_time = time.perf_counter()
    typed_sentence = input()
    end_time = time.perf_counter()
    elapsed_seconds = end_time - start_time

    # split() breaks a sentence into a list of words.
    # For example, "The cat slept" becomes ["The", "cat", "slept"].
    target_words = target_sentence.split()
    typed_words = typed_sentence.split()
    correct_count = 0

    # Check one word at a time. The first word has index 0.
    for index in range(len(target_words)):
        expected_word = target_words[index]

        if index >= len(typed_words):
            # The player ran out of words before the target sentence ended.
            print("Missing word:", expected_word)
        elif typed_words[index] == expected_word:
            correct_count += 1
        else:
            print("You typed:", typed_words[index], "| Expected:", expected_word)

    # If the target has 5 words, their indexes are 0 through 4.
    # Any typed words at index 5 or higher are extra.
    for index in range(len(target_words), len(typed_words)):
        print("Extra word:", typed_words[index])

    # Divide by seconds to get correct words per second.
    # Multiply by 60 to get correct words per minute.
    words_per_minute = correct_count / elapsed_seconds * 60

    # round(value, 1) rounds a number to one decimal place.
    print("\nTime:", round(elapsed_seconds, 1), "seconds")
    print("Correct words:", correct_count, "/", len(target_words))
    accuracy = correct_count / len(target_words) * 100
    print(f"Accuracy: {accuracy:.0f}%")
    print("Speed:", round(words_per_minute, 1), "correct words per minute")

    answer = input("\nPlay again? (y/n): ")
    # strip() removes spaces at the ends. lower() converts letters to lowercase.
    # This lets the player enter " Y " and have it count as "y".
    answer = answer.strip().lower()

    while answer not in ("y", "n"):
        answer = input("Please enter y or n: ")
        answer = answer.strip().lower()

    if answer == "n":
        print("Thanks for playing!")
        break  # Exit the game loop.

    # If the answer was "y", the loop starts another round.
