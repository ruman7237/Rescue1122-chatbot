"""
main.py
-------
Rescue 1122 Driver - Interview Chatbot
A semester AI project simulating an interview with a real Rescue 1122
driver (18 years of experience, posted in Multan, trained at Lahore
Head Office).

This is the entry point of the program. Run it with:
    python main.py

Loop design (semester syllabus style):
---------------------------------------
We use a FLAG-CONTROLLED while loop:

    running = True
    while running:
        ...
        if <exit condition>:
            running = False

A flag-controlled loop is preferred over "while True" because it
clearly shows beginner programmers the role of a boolean condition
variable in controlling loop execution - this is the standard pattern
taught in introductory programming courses. We also use a SENTINEL
VALUE (the words "exit", "quit", "bye"...) typed by the user to decide
when to stop the loop, combined with a break statement for an
immediate, readable exit.
"""

from data import QA_DATA
from logic import find_best_response


def print_welcome():
    print("=" * 60)
    print(" Rescue 1122 Driver - Interview Chatbot")
    print(" Based on a real interview: 18 years experience | Multan")
    print("=" * 60)
    print("Type your question in plain English.")
    print("Type 'help' for topic ideas, or 'exit' / 'quit' / 'bye' to stop.\n")


def print_help():
    topics = [
        "Introduction / about yourself",
        "Experience (18 years)",
        "Multan posting",
        "Lahore training (3 months)",
        "Daily routine",
        "Control room / dispatch system",
        "Ambulance",
        "Fire truck",
        "Water rescue boat",
        "Heavy rescue vehicle",
        "Shehzore (staff transport)",
        "Shift system (morning/evening/night)",
        "Challenges (traffic, pressure, weather)",
        "Teamwork with paramedics",
        "Safety priority",
        "Motivation (saving lives)",
        "Advice for students",
    ]
    print("\nYou can ask about topics like:")
    for topic in topics:
        print(" -", topic)
    print()


def main():
    print_welcome()

    running = True  # flag that controls the loop
    exit_words = ["exit", "quit", "bye", "stop"]

    while running:
        user_input = input("You: ").strip()

        # handle empty input
        if user_input == "":
            print("Bot: Please type something, I'm listening!\n")
            continue

        lowered_input = user_input.lower()

        # sentinel-controlled exit check
        if lowered_input in exit_words:
            print("Bot: Goodbye! Closing the interview chatbot now.")
            running = False
            break

        # help menu
        if lowered_input == "help":
            print_help()
            continue

        # normal Q&A flow using the keyword matching logic
        response = find_best_response(user_input, QA_DATA)
        print("Bot:", response, "\n")


if __name__ == "__main__":
    main()
