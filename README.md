# GuessingGame

A terminal game: find a randomly chosen whole number from 1 to 10 using as few guesses as possible.

## Run

Install Python 3.6 or newer. The game uses only Python's standard library; no additional packages are needed.

From the repository directory, run:

```sh
python3 Guessing.py
```

On Windows with the Python launcher installed, use:

```powershell
py -3 Guessing.py
```

## Play

- Enter a whole number from 1 to 10, inclusive.
- Use the “Too low” and “Too high” hints to narrow down the answer.
- A correct guess ends the game and shows your guess count. Invalid input does not count as a guess.
- Press Ctrl+C to leave at any time. Closing standard input also exits cleanly.

Run the command again to start a new game with a newly chosen number.
