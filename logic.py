"""
logic.py
--------
This file contains the "brain" of the chatbot: a simple keyword
matching function. This is a beginner-friendly style of NLP -
no external libraries are used, just plain Python string matching.

How it works:
1. The user's sentence is converted to lowercase.
2. For every question in the dataset, we count how many of its
   keywords appear inside the user's sentence.
3. Whichever dataset entry gets the highest keyword "score" wins,
   and its answer is returned.
4. If nothing matches at all, a friendly fallback message is shown.
"""


def find_best_response(user_input, qa_data):
    """
    Find the best matching answer for the user's input.

    Parameters:
        user_input (str): the raw text typed by the user
        qa_data (list):   the QA_DATA list imported from data.py

    Returns:
        str: the best matching answer, or a fallback message
    """
    user_input_lower = user_input.lower()

    best_score = 0
    best_answer = None

    for entry in qa_data:
        score = 0
        for keyword in entry["keywords"]:
            if keyword in user_input_lower:
                score += 1

        # Keep track of the entry with the highest keyword score
        if score > best_score:
            best_score = score
            best_answer = entry["answer"]

    if best_answer is None:
        best_answer = (
            "I don't have an exact answer for that question. You can ask me "
            "about Rescue 1122 duties, training, vehicles, shifts, or "
            "challenges. Type 'help' to see some topic ideas."
        )

    return best_answer
