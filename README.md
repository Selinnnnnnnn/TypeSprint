# TypeSprint
A small terminal typing game written in Python. Type a random sentence, see which words you got right, and try to beat your speed in the next round.

## How to run

You need Python 3. The game uses only Python's standard library.

Open a terminal in the folder containing `typing_race.py` and run:

```bash
python typing_race.py
```

If your system uses `python3`, run `python3 typing_race.py` instead.

## How to play

1. Read the sentence and press Enter when you're ready.
2. Type the sentence and press Enter to finish the round.
3. Check your time, word count, and typing speed.
4. Enter `y` to play again or `n` to quit.

## How scoring works

A word counts as correct when it matches the target word in the same position.
Capitalization matters. The game also shows missing and extra words.

Speed is measured in correct words per minute. For example, typing 5 correct
words in 10 seconds gives you a speed of 30 correct words per minute.

## Example round

TypeSprint shows which words you mistyped and calculates your speed using only correct words.

<img width="402" height="176" alt="example round" src="https://github.com/user-attachments/assets/f7a16e6d-3178-4149-8325-771c0593b041" />

