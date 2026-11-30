# Number Guessing Game & Word Counter

A command-line program with two tools in one menu: a number guessing game with a score, and a word counter that reads a text file and shows the most common words.

## Features

**Guessing game**
- The computer picks a random number from 1 to 100 using the `random` module
- You get 10 attempts and are told "Too high" or "Too low" after each guess
- Invalid guesses (text, empty input, out of range) are rejected and do not use up an attempt
- Your score and best score for the session are shown, and you can play again

**Word counter**
- Reads a UTF-8 text file (`sample.txt` by default)
- Ignores case and punctuation
- Shows total words, unique words and the top 10 words in a neat table
- Optional: skip common words like "the" and "and"
- Friendly messages for a missing file, an empty file or a file that is not text

## Scoring rule

The score starts at 100 and drops by 10 for every guess after the first.

| Guesses used | Score |
| --- | --- |
| 1 | 100 |
| 2 | 90 |
| 5 | 60 |
| 10 | 10 |
| Not guessed in 10 attempts | 0 |

## Requirements

- Python 3.10 or newer
- No extra packages

## How to run

Keep `game_and_word_counter.py` and `sample.txt` in the same folder, then run:

```
python3 game_and_word_counter.py
```

## Menu

| Option | Action |
| --- | --- |
| 1 | Play the number guessing game |
| 2 | Count words in a file (press Enter to use `sample.txt`) |
| 3 | Quit |

## Note on common words

Words like "the" and "and" dominate the results, so the word counter can skip them when you answer `y` to the question.
