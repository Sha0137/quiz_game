# quiz_game.py

# Quiz questions stored in a list of dictionaries
quiz_questions = [
    {
        "question": "What is the capital of Japan?",
        "options": ["a. Beijing", "b. Seoul", "c. Tokyo", "d. Bangkok"],
        "answer": "c"
    },
    {
        "question": "What is the chemical symbol for gold?",
        "options": ["a. Au", "b. Ag", "c. Go", "d. Gd"],
        "answer": "a"
    },
    {
        "question": "Which is the largest planet in our solar system?",
        "options": ["a. Earth", "b. Mars", "c. Jupiter", "d. Saturn"],
        "answer": "c"
    },
    # Add more questions here (10-15 total)
]

def run_quiz():
    score = 0
    print("Welcome to the Quiz Game!\n")
    
    for i, q in enumerate(quiz_questions, 1):
        print(f"Q{i}: {q['question']}")
        for option in q["options"]:
            print(option)
        answer = input("Your answer (a/b/c/d): ").lower()
        
        if answer == q["answer"]:
            print("Correct!\n")
            score += 1
        else:
            correct_option = q["answer"]
            print(f"Wrong! The correct answer is {correct_option}.\n")
    
    print(f"Quiz finished! Your score: {score}/{len(quiz_questions)}")

# Run the quiz
if __name__ == "__main__":
    run_quiz()
