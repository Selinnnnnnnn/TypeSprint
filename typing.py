import random
import time

sentences = [
    "I love drinking tea on the morning ferry",
    "The cat fell asleep on the keyboard",
    "I walked along the coast on my way home today",
]

# These values are shared by all rounds in this session.
round_number = 0
best_speed = 0

while True:
    round_number += 1
    print(f"\nRound {round_number}")
    target_sentence = random.choice(sentences)
    print("Type this sentence:", target_sentence)
    input("Press Enter when you're ready...")

    print("Go!")
    start_time = time.perf_counter()
    typed_sentence = input()
    elapsed_seconds = time.perf_counter() - start_time

    # Split each sentence into words and compare them in order.
    target_words = target_sentence.split()
    typed_words = typed_sentence.split()
    correct_count = 0

    # enumerate() gives us both the position and the word at that position.
    for index, expected_word in enumerate(target_words):
        if index >= len(typed_words):
            print("Missing word:", expected_word)
        elif typed_words[index] == expected_word:
            correct_count += 1
        else:
            print("You typed:", typed_words[index], "| Expected:", expected_word)

    # Words beyond the end of the target sentence are extra.
    for extra_word in typed_words[len(target_words):]:
        print("Extra word:", extra_word)

    accuracy = correct_count / len(target_words) * 100
    words_per_minute = correct_count / elapsed_seconds * 60

    # .1f shows one decimal place. .0f shows a whole number.
    print(f"\nTime: {elapsed_seconds:.1f} seconds")
    print(f"Correct words: {correct_count} / {len(target_words)}")
    print(f"Accuracy: {accuracy:.0f}%")
    print(f"Speed: {words_per_minute:.1f} correct words per minute")

    if words_per_minute > best_speed:
        best_speed = words_per_minute
        print("New personal best!")
    print(f"Session best: {best_speed:.1f} correct words per minute")

    answer = input("\nPlay again? (y/n): ").strip().lower()
    while answer not in ("y", "n"):
        answer = input("Please enter y or n: ").strip().lower()

    if answer == "n":
        print("Thanks for playing!")
        break.
