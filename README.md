# Simple Library Management (Python)

A small, beginner-friendly Library Management System written in Python for first-semester students. This is a console-based program that demonstrates basic object-oriented programming, lists/dictionaries, and simple user interaction.

## 💖 Support my Open-Source Journey

I am a software engineer and student dedicated to building tools that give users back their digital agency. If my work has saved you time, solved a technical headache, or improved your workflow, consider supporting my independent development!

☕ **[Support my work on Patreon (Buy Me a Coffee)](https://patreon.com/HussainRazaKhan)** or 
    **NayaPay ID:** `HusineRzaKhan@nayapay`

## Project authors
-  Hussain Raza Khan
-  HussainRazaKhanBaloch@gmail.com
-  https://github.com/HusineRzaKhan

## Description
The program models a small library with a list of books and provides menu-driven operations to display, lend, add, return, search, and remove books. It uses a `Library` class with an internal book list and a lend dictionary to track which user has borrowed a book.

This project is intentionally simple and suitable for learning basic Python programming concepts.

## Features
- Display all available books.
- Lend a book to a user (tracks lent books and removes them from available list).
- Add new books to the library.
- Return lent books (restores them to the available list).
- Search for a book's presence in the library.
- Remove a book permanently from the library.
- Simple menu-driven console UI.

## Files
- `Library Mnagement.py` — The main Python script containing the `Library` class and the menu loop.

## Sample initial data
The script instantiates the library with the following sample books:
- `Asia`
- `Subcontinent`
- `Pakistan`

## Requirements
- Python 3.x installed

No external libraries are required.

## How to run (Windows PowerShell)
Open PowerShell, navigate to the project folder, then run:

```powershell
python "Library Mnagement.py"
```

Note: The filename contains a space; the quotes are important.

## Usage (example session)
After running the program, you will see a numbered menu. Example flows:

- Display books: type `1` and press Enter. The program prints the available books.
- Lend a book: type `2`, then enter the book name and your name when prompted. If the book is available, it will be recorded as lent and removed from the available list.
- Add a book: type `3`, then enter the new book name.
- Return a book: type `4`, then enter the book name to return it to the available list.
- Search for a book: type `5`, then enter the book name to check presence.
- Remove a book: type `6`, then enter the name of the book to remove permanently.
- Exit: type `7` to quit.

After each operation the program asks `Press q to Quit and c to Continue:` — press `c` to return to the menu or `q` to exit.

## Behavior notes / edge cases
- Lending: the program checks whether a book is currently lent; if so, it tells who has it.
- Return: if the book wasn't lent (not present in lend records), the return operation will be rejected.
- Remove: the removal code attempts to safely remove a book; if not present, it warns the user.

## Suggested improvements (good exercises)
- Persist data between runs (e.g., save the book list and lend records to a JSON file).
- Improve string matching when searching (case-insensitive, partial matches, or fuzzy matching).
- Add input validation and nicer formatting for long book lists.
- Build a minimal GUI (Tkinter) or web interface (Flask) for a nicer UI.
- Add unit tests for the `Library` class methods.

## Contribution
This is a student project; contributions are welcome as learning exercises. For small improvements (typo fixes, small feature additions), open a Pull Request with a brief description of the change.

## License
This project is provided for educational purposes. You may use and modify the code for learning. If you want to add a formal license, consider the MIT License.

---
