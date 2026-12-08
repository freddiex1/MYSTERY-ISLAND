# MYSTERY-ISLAND
A Python terminal-based text adventure game where players explore a mysterious island, collect items, manage energy, overcome challenges, and restore the lost lighthouse beacon. Built with Python functions, loops, dictionaries, lists, and automated unit tests.


## Features

- Five explorable locations.
- Player energy tracking.
- Inventory management.
- Collectible items: rope and lantern.
- Location-based challenges.
- Winning and losing conditions.
- Replay functionality.
- Input validation.
- Automated unit tests.

## Game Rules

- Players start at the beach with 5 energy points.
- Each successful movement costs 1 energy point.
- Invalid movements do not consume energy.
- The rope must be collected to cross the old bridge.
- The lantern is required to restore the lighthouse beacon.
- Running out of energy results in Game Over.
- Players can replay after winning or losing.

## Requirements

- Python 3.8 or newer.
- No external dependencies required.

## How to Run

Clone the repository:

    git clone YOUR_REPOSITORY_URL

Navigate into the project folder:

    cd mystery-island

Start the game:

    python3 main.py

## Running Tests

Run the automated tests with:

    python3 -m unittest discover -s tests -v

## Project Structure

    mystery-island/
    ├── main.py
    ├── game.py
    ├── README.md
    ├── .gitignore
    └── tests/
        └── test_game.py

## Known Limitations

This is a terminal-based game.
Player progress is not saved between program runs.

## Author

Developed as a Python learning project.
6. .gitignore
Create a file named .gitignore in your main folder.
__pycache__/
*.py[cod]
.venv/
venv/
.env
.pytest_cache/
.coverage
7. Your GitHub repository description
When you open your GitHub repository, you'll see a Description field.

Paste this:
A Python terminal-based text adventure game where players explore a mysterious island, collect items, manage energy, overcome challenges, and restore the lost lighthouse beacon. Built with Python functions, loops, dictionaries, lists, and automated unit tests.
Suggested GitHub topics:

python · text-adventure · beginner-project · python-game · unittest · learning-python
8. Final commands to push to GitHub
Once you've created all the files, run these commands from your repository folder:
python3 main.py
Run the tests:
python3 -m unittest discover -s tests -v
If everything passes:
git add .
git commit -m "Complete Mystery Island adventure game"
git push
One important note: This version is a cleaned-up, function-based final version of your original game. Keep your earlier checkpoint if you want to compare how far you've come.

You've gone from practising if statements and while loops to building a multi-file Python project with functions and automated tests. That's a solid first project.