
import random
import time

# ==========================================
# 🤑 WHO WANTS TO BE A MILLIONAIRE?
# ==========================================

print("=" * 50)
print("       🤑 WHO WANTS TO BE A MILLIONAIRE?")
print("=" * 50)

name = input("\nEnter your name, contestant: ")

print(f"\nWelcome, {name}!")
print("Answer 15 questions to win ₹1 CRORE!")
print("\nLet's begin!\n")

# Prize money
prizes = [
    1000, 2000, 3000, 5000, 10000,
    20000, 40000, 80000, 160000, 320000,
    640000, 1250000, 2500000, 5000000,
    10000000
]

# Questions database
questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. New Delhi", "C. Kolkata", "D. Chennai"],
        "answer": "B"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A. Venus", "B. Jupiter", "C. Mars", "D. Saturn"],
        "answer": "C"
    },
    {
        "question": "How many days are there in a leap year?",
        "options": ["A. 364", "B. 365", "C. 366", "D. 367"],
        "answer": "C"
    },
    {
        "question": "Who wrote the national anthem of India?",
        "options": ["A. Rabindranath Tagore", "B. Mahatma Gandhi",
                    "C. Bankim Chandra", "D. Sarojini Naidu"],
        "answer": "A"
    },
    {
        "question": "Which is the largest ocean?",
        "options": ["A. Atlantic", "B. Indian",
                    "C. Arctic", "D. Pacific"],
        "answer": "D"
    },
    {
        "question": "What is the chemical symbol for Gold?",
        "options": ["A. Ag", "B. Au", "C. Fe", "D. Go"],
        "answer": "B"
    },
    {
        "question": "How many players are there in a cricket team?",
        "options": ["A. 9", "B. 10", "C. 11", "D. 12"],
        "answer": "C"
    },
    {
        "question": "Which animal is called the King of the Jungle?",
        "options": ["A. Tiger", "B. Elephant",
                    "C. Lion", "D. Leopard"],
        "answer": "C"
    },
    {
        "question": "Which gas do plants absorb?",
        "options": ["A. Oxygen", "B. Carbon Dioxide",
                    "C. Nitrogen", "D. Hydrogen"],
        "answer": "B"
    },
    {
        "question": "Who invented the telephone?",
        "options": ["A. Thomas Edison", "B. Isaac Newton",
                    "C. Alexander Graham Bell", "D. Albert Einstein"],
        "answer": "C"
    },
    {
        "question": "Which is the smallest prime number?",
        "options": ["A. 0", "B. 1", "C. 2", "D. 3"],
        "answer": "C"
    },
    {
        "question": "What is the currency of Japan?",
        "options": ["A. Yuan", "B. Yen", "C. Won", "D. Dollar"],
        "answer": "B"
    },
    {
        "question": "Which is the fastest land animal?",
        "options": ["A. Horse", "B. Lion",
                    "C. Cheetah", "D. Deer"],
        "answer": "C"
    },
    {
        "question": "How many bones are there in an adult human body?",
        "options": ["A. 206", "B. 210", "C. 201", "D. 216"],
        "answer": "A"
    },
    {
        "question": "Which language is primarily used for AI development?",
        "options": ["A. HTML", "B. CSS", "C. Python", "D. SQL"],
        "answer": "C"
    }
]

# Lifelines
lifelines = {
    "5050": True,
    "audience": True,
    "phone": True
}

# Prize checkpoints
safe_levels = [4, 9]

money_won = 0


# ==========================================
# LIFELINE FUNCTIONS
# ==========================================

def use_5050(question):
    print("\n🎯 50:50 LIFELINE")

    correct = question["answer"]

    wrong_options = [
        option[0] for option in question["options"]
        if option[0] != correct
    ]

    removed = random.sample(wrong_options, 2)

    for option in question["options"]:
        if option[0] not in removed:
            print(option)


def audience_poll(question):
    print("\n📊 AUDIENCE POLL")

    correct = question["answer"]
    votes = {}

    correct_votes = random.randint(45, 80)
    remaining = 100 - correct_votes

    wrong_options = [
        option[0] for option in question["options"]
        if option[0] != correct
    ]

    votes[correct] = correct_votes

    for option in wrong_options:
        vote = random.randint(0, remaining)
        votes[option] = vote
        remaining -= vote

    for option in wrong_options:
        votes[option] = max(0, votes[option])

    # Normalize percentages
    total = sum(votes.values())

    for option in ["A", "B", "C", "D"]:
        percentage = round(votes[option] / total * 100)
        print(f"{option}: {percentage}%")


def phone_friend(question):
    print("\n📞 CALLING YOUR FRIEND...")

    time.sleep(1)

    print("Your friend says:")
    print(
        f'I think the answer might be '
        f'{question["answer"]}, but I am not completely sure!'
    )


# ==========================================
# MAIN GAME
# ==========================================

for i, question in enumerate(questions):

    print("\n" + "=" * 50)

    print(f"QUESTION {i + 1}")
    print(f"PRIZE MONEY: ₹{prizes[i]:,}")

    print("=" * 50)

    print("\n" + question["question"])

    for option in question["options"]:
        print(option)

    print("\nAvailable Lifelines:")

    if lifelines["5050"]:
        print("1. 50:50")

    if lifelines["audience"]:
        print("2. Audience Poll")

    if lifelines["phone"]:
        print("3. Phone a Friend")

    print("0. No Lifeline")

    choice = input("\nChoose a lifeline or answer (A/B/C/D): ")
    choice = choice.upper().strip()

    # Lifeline selection
    if choice == "1" and lifelines["5050"]:
        lifelines["5050"] = False
        use_5050(question)

    elif choice == "2" and lifelines["audience"]:
        lifelines["audience"] = False
        audience_poll(question)

    elif choice == "3" and lifelines["phone"]:
        lifelines["phone"] = False
        phone_friend(question)

    elif choice not in ["A", "B", "C", "D", "0"]:
        print("Invalid choice! Please try again.")
        continue

    if choice in ["1", "2", "3"]:
        choice = input("\nEnter your final answer (A/B/C/D): ")
        choice = choice.upper().strip()

    elif choice == "0":
        choice = input("\nEnter your answer (A/B/C/D): ")
        choice = choice.upper().strip()

    if choice not in ["A", "B", "C", "D"]:
        print("Invalid answer! Try this question again.")
        continue

    # Check answer
    if choice == question["answer"]:

        money_won = prizes[i]

        print("\n🎉 CORRECT ANSWER!")
        print(f"💰 You have won ₹{money_won:,}!")

        if i == 4:
            print("🏆 Congratulations! You reached the first safe level!")

        if i == 9:
            print("🏆 Congratulations! You reached the second safe level!")

    else:
        print("\n❌ WRONG ANSWER!")
        print(f"The correct answer was {question['answer']}")

        if i >= 10:
            money_won = prizes[9]
        elif i >= 5:
            money_won = prizes[4]
        else:
            money_won = 0

        break

else:
    print("\n🎊 INCREDIBLE! YOU ANSWERED ALL 15 QUESTIONS!")

    money_won = prizes[-1]


# ==========================================
# FINAL RESULT
# ==========================================

print("\n" + "=" * 50)
print("             🏆 GAME OVER")
print("=" * 50)

print(f"\nContestant: {name}")
print(f"Final Winnings: ₹{money_won:,}")

if money_won == 10000000:
    print("👑 YOU ARE A MILLIONAIRE!")
elif money_won > 0:
    print("👏 WELL PLAYED!")
else:
    print("Better luck next time!")

print("\nThank you for playing!")
print("=" * 50)
