# Rescue 1122 Driver — Interview Chatbot

A Python console-based chatbot built as a **semester AI project**. It simulates
an interview with a real **Rescue 1122 driver** 18 years of experience,
currently posted in **Multan**, trained at the **Lahore Head Office**.

The bot answers questions about his duties, training, vehicles, shifts,
challenges, and motivation, using simple keyword-matching logic (no
external ML libraries required).

---

## Project Structure

```
rescue1122-chatbot/
├── main.py      # Entry point - runs the chat loop
├── data.py      # Dataset of 50 interview Q&A pairs
├── logic.py     # Keyword matching logic (the "brain")
└── README.md    # Project documentation
```

Splitting the project into 3 files (instead of one big file) keeps each
part focused: **data**, **logic**, and **program flow** — a clean,
beginner-friendly structure that's easy for a teacher to review.

---

## How to Run

### Option 1: VS Code / Local machine
1. Make sure Python 3 is installed.
2. Download or clone this folder.
3. Open a terminal inside the project folder.
4. Run:
   ```bash
   python main.py
   ```

### Option 2: Google Colab
1. Create three cells and use `%%writefile` to save each file, e.g.:
   ```python
   %%writefile data.py
   # paste contents of data.py here
   ```
   Repeat for `logic.py` and `main.py`.
2. In a new cell run:
   ```python
   !python main.py
   ```
   Colab will show an input box for you to chat with the bot.

---

## Sample Commands
| Command | What it does |
|---|---|
| `help` | Shows a list of topics you can ask about |
| `exit`, `quit`, `bye`, `stop` | Ends the chat |
| any question | Matched against the dataset and answered |

**Example questions to try:**
- "How many years have you been with Rescue 1122?"
- "What was the training in Lahore like?"
- "Tell me about the ambulance"
- "What happens during the night shift?"
- "What's your advice for students?"

---

## How It Works (Keyword Matching Logic)
This project uses a basic, beginner-style NLP approach — no `sklearn` or
heavy AI libraries needed:

1. The user's sentence is converted to lowercase.
2. For every Q&A entry in `data.py`, the bot counts how many of that
   entry's keywords appear inside the user's sentence.
3. The entry with the **highest keyword score** is selected, and its
   answer is printed.
4. If no keywords match at all, a friendly fallback message is shown
   suggesting the user type `help`.

This is implemented in `logic.py` inside the `find_best_response()`
function.

---

## Loop Type Used (Semester Syllabus Style)

The chat runs inside a **flag-controlled `while` loop**, combined with a
**sentinel value** for exit:

```python
running = True          # the flag
while running:
    user_input = input("You: ")
    if user_input.lower() in exit_words:   # sentinel check
        running = False
        break
    ...
```

This was chosen instead of a plain `while True:` loop because:
- It clearly demonstrates the role of a **boolean flag variable**
  controlling loop execution — a core concept from intro programming.
- It uses a **sentinel value** ("exit"/"quit"/"bye"/"stop") typed by the
  user, which is a standard pattern for ending interactive programs.
- The `break` statement gives an immediate, readable exit once the
  sentinel is detected.

---

## Dataset Topics Covered
The 50 Q&A pairs in `data.py` cover:
- Introduction & 18 years of experience
- Multan posting & Lahore Head Office training (originally 6 months,
  shortened to 3 due to staff shortage)
- Daily routine & control room/dispatch system
- Vehicles: ambulance, fire truck, water rescue boats, heavy rescue
  vehicles, shehzore
- Shift system (morning 8–3, evening 3–10, night 10–8)
- Challenges: traffic, pressure, weather
- Teamwork with paramedics & safety priority
- Motivation, memorable rescues, and advice for students

---

## Credits
This project is based on a real interview with my father, a Rescue 1122
driver with 18 years of service.# Rescue1122-chatbot
