# 🎯 Number Guessing Game (Streamlit)

A fun and interactive number guessing game built with **Python** and **Streamlit**.
The computer picks a secret number between 1 and 100, and you try to guess it. After each guess, the game tells you whether to go higher or lower, until you find the right number.

This project started as a terminal-based game (`main.py`) and was then rebuilt with a graphical user interface (`app.py`) using Streamlit.

---

## ✨ Features

- 🎲 **Random secret number** between 1 and 100 for every new game
- ⬆️⬇️ **Smart hints**: tells you to try a higher or lower number after each guess
- 🔢 **Attempt counter** showing how many tries you have used
- 📜 **Guess history** listing all your previous guesses (newest first)
- 🎈 **Celebration balloons** when you find the correct number
- 🔄 **New game button** to start over at any time
- 🛡️ **Input validation**: only whole numbers from 1 to 100 are accepted
- 🖥️ **Two versions**: a terminal version and a web (GUI) version

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Main programming language |
| Streamlit | Building the web interface |
| random (built-in) | Generating the secret number |
| PyCharm | Development environment |
| Git & GitHub | Version control and hosting |

---

## 📁 Project Structure

```
02-SayiTahminOyunu/
├── app.py      # Streamlit web version (graphical interface)
├── main.py     # Terminal version (text-based game)
└── README.md   # Project documentation
```

---

## 🚀 Installation

1. **Clone the repository**

```bash
git clone https://github.com/anargaziev/02-SayiTahminOyunu.git
cd 02-SayiTahminOyunu
```

2. **Install Streamlit**

```bash
pip install streamlit
```

---

## ▶️ Usage

**Web version (recommended):**

```bash
streamlit run app.py
```

Your browser will open automatically at `http://localhost:8501`.

**Terminal version:**

```bash
python main.py
```

---

## 🧠 How It Works

- **`random.randint(1, 100)`**: Picks the secret number at the start of each game.
- **`st.session_state`**: Streamlit re-runs the whole script after every click. Without memory, the secret number would change on every guess! The secret number, attempt count, guess history and game status are stored in `st.session_state` so they stay the same during a game.
- **`new_game()` function**: Resets all values in one place, used both at the start and when the "New game" button is clicked.
- **`st.form` with `clear_on_submit=True`**: Groups the input box and the "Guess" button, and clears the box after each guess.
- **`st.number_input`**: Accepts only whole numbers between 1 and 100, so invalid input is not possible.
- **`if / elif / else`**: Compares the guess with the secret number and gives the right hint.
- **`st.info`, `st.success`, `st.metric`, `st.balloons`**: Show hints, the win message, the attempt counter and the celebration effect.
- **Disabled button**: When the game is won, the "Guess" button is disabled until a new game starts.

---

## 📚 What I Learned

- Converting a terminal game with a `while` loop into an event-driven web app
- Keeping data between clicks with `session_state`
- Writing reusable functions (`new_game()`)
- Using forms, number inputs, metrics and visual feedback in Streamlit
- Writing clean code with English variable names
- Updating an existing GitHub project with commit and push

---

## 🔮 Future Improvements

- [ ] Difficulty levels (easy: 1–50, medium: 1–100, hard: 1–500)
- [ ] Limited number of attempts
- [ ] Best score (fewest attempts) record
- [ ] "Warmer / colder" hints based on distance to the secret number
- [ ] Deploy the app online with Streamlit Community Cloud

---

## 👤 Author

**Anar Gaziyev**
GitHub: [@anargaziev](https://github.com/anargaziev)

This project is part of my journey to becoming an AI Engineer, where I build one project at a time and share it on GitHub.
