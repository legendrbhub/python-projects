# 🧠 Quiz Game (Python — CLI + Optional Tkinter GUI)

A simple, clean, and fun **multiple-choice Quiz Game** written in **pure Python**.  
It runs in the **terminal** (CLI) by default and includes an **optional Tkinter GUI** version (commented in the code) using only built-in libraries.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.7%2B-3776AB?logo=python&logoColor=white" alt="Python Version">
  <img src="https://img.shields.io/badge/Runtime-CLI%20%2B%20Tkinter-ff69b4" alt="Runtime">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/PRs-welcome-blueviolet" alt="PRs Welcome">
</p>


---

## 📋 Table of Contents

- Features
- Demo (CLI)
- Quick Start
- How It Works
- Project Structure
- Customization
- Optional: Tkinter GUI
- Troubleshooting
- Contributing
- License

---

## ✨ Features

- ✅ **Asks all questions** in sequence (no random selection by default)
- 📝 **Multiple-choice** (A/B/C/D) with immediate feedback
- 🧮 **Score tracking** + friendly end messages
- 🧼 **Input validation** on initial “yes/no” prompt
- 🧰 **Standard library only** — no third-party dependencies
- 🪟 **Optional GUI** version using **Tkinter** (commented in the code)

---

## 🎬 Demo (CLI)

```text
##################################
Welcome to the Quiz Game!
##################################
Do you want to play the quiz game? (yes/no): yes
Your choice is: YES
##################################
You chose to play.
Great! Let's start the game.
##################################

What is the capital of France?
A. Paris
B. London
C. Berlin
D. Madrid
Your answer (A/B/C/D): A
Correct!

What is 2 + 2?
A. 3
B. 4
C. 5
D. 6
Your answer (A/B/C/D): B
Correct!

... (continues for all questions)

Your final score is 5/5
##################################
Excellent! You got all answers correct!
##################################