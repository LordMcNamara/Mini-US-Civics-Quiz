import threading
import time
import random

TIME_LIMIT = 30 #seconds

questions = [
    {
        "question": "Which branch of government has the power to declare war?",
        "choices": ["A) Executive", "B) Legislative", "C) Judicial", "D) State Governments"],
        "answer": "B",
        "explanation": "Article I, Section 8 of the U.S. Constitution grants Congress the power to declare war."
    },
    {
        "question": "How many amendments does the U.S. Constitution currently have?",
        "choices": ["A) 10", "B) 21", "C) 27", "D) 33"],
        "answer": "C",
        "explanation": "The Constitution has 27 amendments, with the most recent ratified in 1992."
    },
    {
        "question": "What is the supreme law of the land in the United States?",
        "choices": ["A) The Declaration of Independence", "B) The U.S. Constitution", "C) The Bill of Rights", "D) Federal Statutes"],
        "answer": "B",
        "explanation": "The U.S. Constitution is the supreme law of the land."
    },
    {
        "question": "Which is NOT a right outlined in the 1st Amendment?",
        "choices": ["A) Speech", "B) Assembly", "C) Petition", "D) Happiness"],
        "answer": "D",
        "explanation": "Happiness was a right outlined in the Declaration of Independance, not the Constitution"
    },
    {
        "question": "If the President & Vice President were to die or step down, who would become the President?",
        "choices": ["A) The Speaker of the House", "B) The Secratary of State", "C) The President of the Senate", "D) Nobody, a new election would happen"],
        "answer": "A",
        "explanation": "The Speaker of the House, being third in the line of sucession would become the President."
    },
    {
        "question": "What is the job of the Vice President?",
        "choices": ["A) Nothing", "B) Campaigning", "C) President of the Senate", "D) Chief Diplomat"],
        "answer": "C",
        "explanation": "The Vice President's job is to serve as the President of the Senate."
    },
    {
        "question": "How many U.S. Senators are there?",
        "choices": ["A) 75", "B) 100", "C) 50", "D) 435"],
        "answer": "B",
        "explanation": "There are 100 members of the Senate, with there being 2 from each state."
    },
    {
        "question": "Which is NOT an example of a Civic Duty?",
        "choices": ["A) Paying Taxes", "B) Voting", "C) Serving on a Jury", "D) Attending School"],
        "answer": "B",
        "explanation": "Voting is an example of a Civic Responcibility, as it is not a required action."
    },
    {
        "question": "Which is a job of the President?",
        "choices": ["A) Chief Diplomat", "B) Commander in Chief", "C) Chief Legislator", "D) All of the Above"],
        "answer": "D",
        "explanation": "The president has many jobs, among them are Chief Diplomat, Chief Legislator, & Commander in Chief."
    },
    {
        "question": "What branch of the government has the most power?",
        "choices": ["A) Executive", "B) Judicial", "C) Legislative", "D) None"],
        "answer": "D",
        "explanation": "No branch holds the most power. Each branch can 'check' another, leading to all branches being equal."
    }

]

def timed_imput(prompt, timeout):
    answer = [None]

    def get_imput():
        answer[0] = input(prompt).strip().upper()

    thread = threading.Thread(target=get_imput)
    thread.daemon = True
    thread.start()    

    thread.join(timeout)
    return answer[0]

def run_quiz():
    score = 0
    random.shuffle(questions)

    print("\n Mini Constitution & Civics Quiz")
    print(f"You have {TIME_LIMIT} seconds per question.\n")

    for q in questions:
        print(q["question"])
        for choice in q["choices"]:
            print(choice)

        start_time = time.time()
        user_answer = timed_imput("Your answer (A/B/C/D): ", TIME_LIMIT)
        elapsed = int(time.time() - start_time)    

        if user_answer is None:
            print("\n⏱ Time’s up!")
            print(f"❌ Incorrect. The correct answer is {q['answer']}.")
        elif user_answer == q["answer"]:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Incorrect. The correct answer is {q['answer']}.")

        print(f"Explanation: {q['explanation']}\n")
        print(f"Time taken: {elapsed} seconds\n")
        print("-" * 50)

    print(f"Quiz Over! Your final score is {score} out of {len(questions)}.")

    if score == len(questions):
        print("🏆 Perfect score! You really know your civics!")
    elif score >= len(questions) // 2:
        print("🎉 Good job! You have a solid understanding of civics.")
    else:
        print("📚 Keep studying! Civics knowledge is important.")

run_quiz()
