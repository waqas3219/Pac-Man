## High scores

The game loads the JSON file configured by `highscore_filename` at startup. Relative paths start in the directory where you launch the game. Use a dedicated score file, separate from the configuration. JSON keeps the small list readable and requires only the Python standard library.

After victory or game over, enter up to ten ASCII letters, digits or spaces. Press Enter to submit or Escape to skip. The game trims outer spaces, converts letters to uppercase and keeps the ten highest non-negative integer scores. Earlier entries win ties. Open HIGHSCORES in the main menu to see the rankings.

A missing file starts an empty list. Saving writes a temporary file before replacing the previous one. If the file cannot be read, back it up and repair or rename it before retrying. The terminal shows the error.
