# Bondowoso Tourism Quiz 🏞️

🇬🇧 A terminal-based quiz game built with Python about tourist destinations in Bondowoso, East Java, Indonesia.

🇮🇩 Game kuis berbasis terminal dengan Python tentang tempat wisata di Bondowoso, Jawa Timur.

🇰🇷 인도네시아 동부 자바 본도워소의 관광지를 주제로 한 Python 터미널 퀴즈 게임입니다.

---

## Table of Contents
1. [Project Overview](#1-project-overview)
2. [Quiz Topic and Reason](#2-quiz-topic-and-reason)
3. [How to Run](#3-how-to-run)
4. [Features](#4-features)
5. [How to Play](#5-how-to-play)
6. [Scoring Rules](#6-scoring-rules)
7. [Input and Error Handling](#7-input-and-error-handling)
8. [File Structure](#8-file-structure)
9. [Code Design (Classes and Methods)](#9-code-design-classes-and-methods)
10. [Data File: state.json](#10-data-file-statejson)
11. [Testing](#11-testing)
12. [Git Workflow](#12-git-workflow)
13. [Screenshots](#13-screenshots)
14. [Author](#14-author)
15. [Reflection](#15-reflection)

---

## 1. Project Overview
**Bondowoso Tourism Quiz** is a Python console program for playing multiple-choice quizzes about tourist destinations in Bondowoso, East Java.

Users can:
- play the quiz and get a score,
- add their own quiz questions,
- view the list of saved quizzes,
- check the best score and the full play history,
- delete quizzes they no longer need.

All data (quizzes, best score, and play history) is saved to `state.json`, so nothing is lost after the program is closed.

This project was created for **Mission 2: Build a Quiz Game with Python** to practice:

| Area | What was practiced |
|---|---|
| Python basics | variables, `int` / `str` / `bool` / `list` / `dict`, `if / elif / else`, `for` / `while`, functions with parameters and return values |
| Classes and objects | `Quiz` and `QuizGame` classes, `__init__`, `self`, attributes and methods |
| File I/O | reading/writing JSON with UTF-8 encoding, error handling with `try / except` |
| Git & GitHub | `init`, `add`, `commit`, `push`, `pull`, `checkout`, `clone`, branch and merge |

---

## 2. Quiz Topic and Reason
**Topic:** Tourist destinations in Bondowoso, East Java (as an alternative holiday destination in Indonesia)

**Reason:**
I am a native of Bondowoso, so I know and understand the region and its tourist spots first-hand.
Bondowoso has many attractive destinations, such as Ijen Crater, Wurung Crater, and megalithic sites, but it is not yet as well known as other tourist regions in Indonesia.
Through this quiz, I want to introduce the richness of Bondowoso's tourism to more people.

**Places and topics covered in the default quizzes:**

| No | Topic | Fact behind the question |
|---|---|---|
| 1 | Kota Tape | Bondowoso's nickname, from its famous fermented cassava (*tape*) |
| 2 | Ijen Crater | Natural "blue fire"; the area is shared by Bondowoso and Banyuwangi |
| 3 | Wurung Crater | Rolling green savanna hills |
| 4 | Meaning of "wurung" | Javanese word for "failed / cancelled" |
| 5 | Megalithic sites | Many prehistoric stone relics (sarcophagi, dolmens, menhirs) |
| 6 | Gerbong Maut Monument | Commemorates the 1947 prisoner train tragedy |
| 7 | Blawan | Natural hot spring inside a coffee plantation near Ijen |
| 8 | Bondowoso Republik Kopi | Branding for Bondowoso's arabica coffee |

---

## 3. How to Run

### Requirements
- Python **3.10 or higher**
- No external libraries (standard library only: `json`, `os`, `random`, `datetime`)

### Steps
```bash
# 1. Clone the repository
git clone https://github.com/autonote888/week2-quiz-game.git

# 2. Move into the project folder
cd week2-quiz-game

# 3. Check the Python version
python --version

# 4. Run the program
python main.py
```

> Always run **`main.py`**. The other `.py` files are modules imported by `main.py`.

---

## 4. Features

### Main menu
```
========================================
 Quiz Wisata Bondowoso
========================================
1. Play Quiz
2. Add Quiz
3. Quiz List
4. Check Score
5. Delete Quiz
6. Exit
========================================
Pilih:
```

| No | Menu | Description |
|---|---|---|
| 1 | **Play Quiz** | Choose the number of questions; questions are shuffled and answered one by one (type `0` for a hint); then see the result (number correct and score) |
| 2 | **Add Quiz** | Add a new quiz: question, 4 choices, correct answer number (1-4), and an optional hint. Saved to `state.json` immediately |
| 3 | **Quiz List** | View all saved questions. 💡 marks quizzes that have a hint |
| 4 | **Check Score** | View the best score and a table of every game played |
| 5 | **Delete Quiz** | Choose a quiz number (0 = cancel), confirm with `y/n`, and the file is updated immediately |
| 6 | **Exit** | Save all data and exit |

### Required features (Mission 2)
- ✅ Menu with Play Quiz, Add Quiz, Quiz List, Check Score, and Exit
- ✅ At least 5 quizzes on the chosen topic (8 default quizzes)
- ✅ Added quizzes and the best score remain after restarting (file storage)

### Bonus challenges completed
| Bonus | Feature | How it works |
|---|---|---|
| 🔀 Random order | Questions are shuffled every game | `random.shuffle()` on a **copy** of the list, so the original order in Quiz List and `state.json` does not change |
| 🎯 Number of questions | The player chooses how many questions to play | Takes the first *N* questions from the shuffled list |
| 💡 Hint | Each quiz can have a hint | Type `0` while answering; each hint used costs 5 points |
| 🗑️ Delete quiz | Remove a quiz | Asks for confirmation, then updates `state.json` |
| 📜 Score history | Every game is recorded | Date/time, questions played, correct answers, hints used, and score |

---

## 5. How to Play

### Example game
```
Pilih: 1
Berapa soal yang ingin dimainkan? (1-8): 3

Soal 1. Kawah Wurung di Bondowoso terkenal dengan pemandangan apa?
  1. Padang savana berbukit hijau
  2. Danau air asam
  3. Pantai pasir hitam
  4. Hutan mangrove
Jawaban (1-4, 0 = hint): 0
💡 Petunjuk: Tempat ini cocok untuk berfoto dengan latar rumput yang luas.  (skor -5)
Jawaban (1-4, 0 = hint): 1
✅ Benar!

Soal 2. ...
Jawaban (1-4, 0 = hint): 3
❌ Salah. Jawaban yang benar: 2. Kota Tape

...

========================================
 Hasil: 2 dari 3 benar
 Hint dipakai: 1 kali (-5)
 Skor : 62
========================================
🏆 Selamat! Skor terbaik baru: 62
```

### Example of adding a quiz
```
Pilih: 2

=== Tambah Kuis Baru ===
Pertanyaan: Air terjun kembar di Bondowoso bernama apa?
Pilihan 1: Tancak Kembar
Pilihan 2: Coban Rondo
Pilihan 3: Madakaripura
Pilihan 4: Tumpak Sewu
Nomor jawaban yang benar (1-4): 1
Petunjuk/hint (boleh dikosongkan, tekan Enter):
✅ Kuis berhasil ditambahkan dan disimpan! Total kuis sekarang: 9
```

### Example of Check Score
```
🏆 Skor terbaik Anda: 95

=== Riwayat Permainan ===
No  Tanggal & Waktu       Benar   Hint  Skor
1   2026-12-04 16:30:15   2/3     1     62
2   2026-12-04 16:35:02   8/8     1     95
```

> The program interface and quiz content are in Indonesian.

---

## 6. Scoring Rules
1. **Base score** = `round(correct answers / questions played × 100)`
2. **Hint penalty** = `5 points × number of questions where a hint was used`
3. **Final score** = `max(0, base score − hint penalty)` (the score never goes below 0)

| Situation | Base score | Hints | Final score |
|---|---|---|---|
| 3 of 3 correct, no hint | 100 | 0 | **100** |
| 3 of 3 correct, 1 hint | 100 | 1 | **95** |
| 2 of 3 correct, 1 hint | 67 | 1 | **62** |
| 0 of 3 correct, 2 hints | 0 | 2 | **0** |

- Viewing the hint for the **same question** more than once is only counted **once**.
- The **best score** is updated only when a new score is **higher** than the previous best.

---

## 7. Input and Error Handling
Every number input (menu, answer, number of questions, delete number) is handled by one shared method, `get_number()`.

| Case | Example | Behavior |
|---|---|---|
| Spaces around input | `' 1 '` | Spaces are removed → read as `1` |
| Empty input | *(Enter only)* | Message → ask again |
| Not a number | `abc` | Message → ask again |
| Out of range | menu `9`, answer `5` | Message → ask again |
| Empty text | empty question / choice | Message → ask again |
| Invalid confirmation | `x` at `(y/n)` | Message → ask again |
| `Ctrl+C` / EOF | — | Data is saved, message is shown, program exits safely (no crash) |
| `state.json` missing | first run / file deleted | Default quizzes are used |
| `state.json` corrupted | file contains only `{` | Message → default quizzes restored and saved |

---

## 8. File Structure
```
week2-quiz-game/
├── main.py              # Program entry point (run this file)
├── quiz_game.py         # QuizGame class: menu, features, input handling, save/load state.json
├── quiz.py              # Quiz class: one question (display, check answer, hint, dict conversion)
├── default_quizzes.py   # 8 default quizzes about Bondowoso tourism (with hints)
├── state.json           # Data file (quizzes, best score, play history)
├── docs/                # Screenshots for submission
├── README.md            # Project documentation
└── .gitignore           # Files excluded from Git (__pycache__, venv, .vscode)
```

### How the files work together
```
main.py ──► quiz_game.py (QuizGame) ──► quiz.py (Quiz)
                 │
                 ├──► default_quizzes.py (default data)
                 │
                 └──► state.json (read / write, UTF-8)
```

---

## 9. Code Design (Classes and Methods)

### `Quiz` (quiz.py): represents one question
| Attribute | Type | Description |
|---|---|---|
| `question` | str | Question text |
| `choices` | list of 4 str | Answer choices |
| `answer` | int (1-4) | Number of the correct choice |
| `hint` | str | Hint (empty `""` if none) |

| Method | Description |
|---|---|
| `display(number)` | Prints the question and its 4 numbered choices |
| `is_correct(user_answer)` | Returns `True` if the answer is correct, otherwise `False` |
| `has_hint()` | Returns `True` if the quiz has a hint |
| `to_dict()` | Converts the object to a `dict` (for saving to JSON) |
| `from_dict(data)` | *(class method)* Creates a `Quiz` from a `dict` and validates the data |

### `QuizGame` (quiz_game.py): manages the whole game
| Attribute | Type | Description |
|---|---|---|
| `quizzes` | list of `Quiz` | All quizzes |
| `best_score` | int or `None` | Best score (`None` = never played) |
| `history` | list of dict | Records of every game |

| Group | Method | Description |
|---|---|---|
| File | `load_state()` | Loads `state.json`; handles missing/corrupted files |
| File | `save_state()` | Saves quizzes, best score, and history to `state.json` |
| Input | `get_number(prompt, min, max)` | Safe number input (spaces, empty, non-number, range) |
| Input | `get_text(prompt)` | Text input that cannot be empty |
| Input | `get_yes_no(prompt)` | `y` / `n` confirmation |
| Menu | `show_menu()` | Prints the main menu |
| Feature | `play_quiz()` | Game flow: choose count, shuffle, answer, result |
| Feature | `ask_answer(quiz)` | Asks for an answer; `0` shows the hint |
| Feature | `add_quiz()` | Adds and saves a new quiz |
| Feature | `show_quiz_list()` | Shows all questions |
| Feature | `delete_quiz()` | Deletes a quiz after confirmation |
| Score | `add_history(...)` | Records one game |
| Score | `update_best_score(score)` | Updates the best score if the new one is higher |
| Score | `show_best_score()` | Shows the best score and history table |
| Loop | `run()` | Main menu loop; catches `Ctrl+C` / EOF |

---

## 10. Data File: `state.json`
- **Location:** project root folder (`state.json`, next to `main.py`)
- **Encoding:** UTF-8 (`encoding="utf-8"` when reading and writing; `ensure_ascii=False` keeps non-ASCII characters readable)
- **Role:** keeps quizzes, the best score, and the play history after the program is closed

### When is it read / written?
| Moment | Action |
|---|---|
| Program starts | **Read** (or use default quizzes if missing/corrupted) |
| Quiz added / deleted | **Write** |
| After every game | **Write** (history and best score) |
| Exit (menu 6) | **Write** |
| `Ctrl+C` / EOF | **Write** (save if possible) |
| File corrupted | **Write** (restore default quizzes) |

### Structure
```json
{
  "quizzes": [
    {
      "question": "Bondowoso terkenal dengan makanan khas dari singkong yang difermentasi. Karena itu Bondowoso dijuluki kota apa?",
      "choices": ["Kota Apel", "Kota Tape", "Kota Reog", "Kota Batik"],
      "answer": 2,
      "hint": "Makanan ini rasanya manis dan sedikit asam karena proses fermentasi."
    }
  ],
  "best_score": 95,
  "history": [
    {"date": "2026-12-04 16:30:15", "total": 3, "correct": 3, "hints": 1, "score": 95}
  ]
}
```

| Key | Type | Description |
|---|---|---|
| `quizzes` | list | List of quizzes |
| `question` | str | Question text |
| `choices` | list (4 str) | Four answer choices |
| `answer` | int (1-4) | Number of the correct choice |
| `hint` | str | Hint (may be empty `""`) |
| `best_score` | int or `null` | Best score (0-100); `null` if no game has been played |
| `history` | list | Play history |
| `date` | str | Date and time of the game (`YYYY-MM-DD HH:MM:SS`) |
| `total` | int | Number of questions played |
| `correct` | int | Number of correct answers |
| `hints` | int | Number of hints used |
| `score` | int | Final score of that game |

> Older files without `hint` or `history` can still be loaded: missing values default to `""` and `[]`.

---

## 11. Testing
All self-check test cases from the mission were run manually.

| Test | Expected result | Result |
|---|---|---|
| Type `' 1 '` (with spaces) in the menu | Feature 1 runs | ✅ |
| Type `abc` in the menu | Message, asks again | ✅ |
| Type `9` in the menu | Message, asks again | ✅ |
| Press Enter without typing | Message, asks again | ✅ |
| Press `Ctrl+C` while running | Message, safe exit | ✅ |
| Delete `state.json` and run | Runs with default quizzes | ✅ |
| Change `state.json` to only `{` and run | Message, default quizzes restored | ✅ |
| Add a quiz, exit, run again | Added quiz is still there | ✅ |
| Record a best score, exit, run again | Best score is still there | ✅ |
| Answer `0` / `5` during a quiz | Message, asks again (`0` shows hint) | ✅ |
| Delete a quiz, exit, run again | Deleted quiz is gone | ✅ |

---

## 12. Git Workflow
- Every feature was committed separately with a descriptive message (`Feat:`, `Docs:`, `Refactor:`, `Chore:`).
- Features were developed on branches and merged into `main`:
  - `feature/play-quiz` → Play Quiz feature
  - `feature/bonus` → all bonus challenges
- `git clone` and `git pull` were practiced: a change was made and pushed from a cloned folder, then pulled into the original folder.

| Command | Used for |
|---|---|
| `git init` | Create the local repository |
| `git add` / `git commit` | Save each feature as a commit |
| `git push` | Upload commits to GitHub |
| `git checkout -b` | Create and switch to feature branches |
| `git merge --no-ff` | Merge feature branches into `main` |
| `git clone` | Copy the repository to another folder |
| `git pull` | Get changes from GitHub into the original folder |

View the history:
```bash
git log --oneline --graph
```

---

## 13. Screenshots
Screenshots of the development environment, program execution, and `git log --oneline --graph` are in the [`docs/`](docs/) folder.

---

## 14. Author
- **Name:** Yusuf Hambali
- **GitHub:** [@autonote888](https://github.com/autonote888)
- **Mission:** Week 2 – Build a Quiz Game with Python

---

### Git Practice Note
This section was added from the `git clone` folder, then pulled into the original folder with `git pull`.



The hardest part for me was understanding the Git workflow, especially the staging area, branching and merging, and the difference between the cloned folder and my original folder during the pull exercise, and I was also confused at first about why my program crashed when I pressed Ctrl+C. I solved these problems by working in small steps, running the program after every change, checking git status and git log often, and reading the error messages carefully until I understood the cause. An AI assistant helped me a lot by explaining each concept step by step and giving example code, but I realize I still have much to learn so that I can understand and write code on my own without relying too much on AI.