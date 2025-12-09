print("##################################")
print("Welcome to the Quiz Game!")
print("##################################")

import random

def quiz_game():
    score = 0
    questions = {
        "What is the capital of France?": ["A. Paris", "B. London", "C. Berlin", "D. Madrid"],
        "What is 2 + 2?": ["A. 3", "B. 4", "C. 5", "D. 6"],
        "What is the largest planet in our solar system?": ["A. Earth", "B. Mars", "C. Jupiter", "D. Saturn"],
        "Who wrote 'To Kill a Mockingbird'?": ["A. Harper Lee", "B. Mark Twain", "C. J.K. Rowling", "D. Ernest Hemingway"],
        "What is the boiling point of water in Celsius?": ["A. 90°C", "B. 100°C", "C. 110°C", "D. 120°C"],
    }

    answers = {
        "What is the capital of France?": "A",
        "What is 2 + 2?": "B",
        "What is the largest planet in our solar system?": "C",
        "Who wrote 'To Kill a Mockingbird'?": "A",
        "What is the boiling point of water in Celsius?": "B",
    }

# dont randowmly select questions i want you to ask all the questions
    for question, options in questions.items(): 
        print("\n" + question)
        for option in options:
            print(option)
        user_answer = input("Your answer (A/B/C/D): ").strip().upper()
        if user_answer == answers[question]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer is {answers[question]}.")
    print(f"\nYour final score is {score}/{len(questions)}")
    print("##################################")
    if score == len(questions):
        print("Excellent! You got all answers correct!")
    elif score >= len(questions) - 1:
        print("Great job! You got most answers correct.")
    elif score >= 1:
        print("Good effort! You got some answers correct.")
    else:
        print("Better luck next time! You didn't get any answers correct.")

    # Uncomment below to randomly select 3 questions instead of asking all
    # score = 0
    # for question, options in random.sample(list(questions.items()), 3): 
    #     print("\n" + question)
    #     for option in options:
    #         print(option)
    #     user_answer = input("Your answer (A/B/C/D): ").strip().upper()
    #     if user_answer == answers[question]:
    #         print("Correct!")
    #         score += 1
    #     else:
    #         print(f"Wrong! The correct answer is {answers[question]}.")
    # print(f"\nYour final score is {score}/3")   
    # if score == 3:
    #     print("Excellent! You got all answers correct!")
    # elif score == 2:
    #     print("Great job! You got most answers correct.")
    # elif score == 1:
    #     print("Good effort! You got some answers correct.")
    # else:
    #     print("Better luck next time! You didn't get any answers correct.")

if __name__ == "__main__":
    play = input("Do you want to play the quiz game? (yes/no): ").strip().lower()
    if play != "yes" and play != "no":
        print("Please select a valid option. Goodbye!")
        exit()
    elif play == "no":
        print("Your choice is:", play.upper())
        print("##################################")
        print("You chose not to play. Goodbye!")
        print("##################################")
        exit()
    elif play == "yes":
        print("Your choice is:", play.upper())
        print("##################################")
        print("You chose to play.")
        print("Great! Let's start the game.")
        print("##################################")
        quiz_game()
        print("##################################")




# # now lets create the same quiz game but with a GUI using tkinter
# # use only in build libraries no other libraries
# import tkinter as tk
# from tkinter import messagebox
# from tkinter import simpledialog
# import random
# from functools import partial

# class QuizGame:
#     def __init__(self, root):
#         self.root = root
#         self.root.geometry("500x400")
#         print("Do you want to play the quiz game? (yes/no): ")
#         play = simpledialog.askstring("Quiz Game", "Do you want to play the quiz game? (yes/no): ").strip().lower()
#         if play != "yes" and play != "no":
#             messagebox.showinfo("Invalid Option", "Please select a valid option. Goodbye!")
#             root.destroy()
#             return
#         elif play == "no":
#             messagebox.showinfo("Goodbye", "You chose not to play. Goodbye!")
#             root.destroy()
#             return
#         elif play == "yes":
#             messagebox.showinfo("Let's Start", "You chose to play. Great! Let's start the game.")
#         self.root.title("Quiz Game")
#         self.score = 0
#         self.question_index = 0

#         self.questions = {
#             "What is the capital of France?": ["A. Paris", "B. London", "C. Berlin", "D. Madrid"],
#             "What is 2 + 2?": ["A. 3", "B. 4", "C. 5", "D. 6"],
#             "What is the largest planet in our solar system?": ["A. Earth", "B. Mars", "C. Jupiter", "D. Saturn"],
#             "Who wrote 'To Kill a Mockingbird'?": ["A. Harper Lee", "B. Mark Twain", "C. J.K. Rowling", "D. Ernest Hemingway"],
#             "What is the boiling point of water in Celsius?": ["A. 90°C", "B. 100°C", "C. 110°C", "D. 120°C"],
#         }

#         self.answers = {
#             "What is the capital of France?": "A",
#             "What is 2 + 2?": "B",
#             "What is the largest planet in our solar system?": "C",
#             "Who wrote 'To Kill a Mockingbird'?": "A",
#             "What is the boiling point of water in Celsius?": "B",
#         }

#         self.question_list = list(self.questions.keys())
#         random.shuffle(self.question_list)

#         self.question_label = tk.Label(root, text="", wraplength=400, font=("Arial", 14))
#         self.question_label.pack(pady=20)

#         self.buttons = []
#         for i in range(4):
#             btn = tk.Button(root, text="", width=30, command=partial(self.check_answer, i))
#             btn.pack(pady=5)
#             self.buttons.append(btn)

#         self.next_question()

#     def next_question(self):
#         if self.question_index < len(self.question_list):
#             question = self.question_list[self.question_index]
#             self.question_label.config(text=question)
#             for i, option in enumerate(self.questions[question]):
#                 self.buttons[i].config(text=option)
#         else:
#             self.end_quiz()

#     def check_answer(self, selected_option):
#         question = self.question_list[self.question_index]
#         if self.questions[question][selected_option][0] == self.answers[question]:
#             self.score += 1
#         self.question_index += 1
#         self.next_question()

#     def end_quiz(self):
#         self.question_label.config(text=f"Quiz finished! Your score: {self.score}/{len(self.questions)}")
#         for btn in self.buttons:
#             btn.pack_forget()

# if __name__ == "__main__":
#     root = tk.Tk()
#     quiz_game = QuizGame(root)
#     root.mainloop()
