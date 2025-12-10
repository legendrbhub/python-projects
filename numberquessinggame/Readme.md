# 🎲 Number Guessing Game (Python — CLI)

A simple and fun **Number Guessing Game** written in pure Python for the command line.  
Try to guess a randomly chosen number in as few attempts as possible!

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.6%2B-3776AB?logo=python&logoColor=white" alt="Python Version">
  <img src="https://img.shields.io/badge/Runtime-CLI-blue" alt="Runtime">
  <img src="https://img.shields.io/badge/License-MIT-green" alt="MIT License">
</p>

---

## 📋 Table of Contents

- [Features](#-features)
- [Demo](#-demo)
- [Quick Start](#-quick-start)
- [How It Works](#-how-it-works)
- [Project Structure](#-project-structure)
- [Customization](#-customization)
- [License](#-license)

---

## ✨ Features

- ✅ User chooses the maximum number for the guessing range
- 🎲 Random number is generated each game
- 🔁 Unlimited guesses until the correct number is found
- 💡 Hints if your guess is too high or too low
- 🧼 Input validation for numbers only
- 🐍 Pure Python, no third-party libraries required

---

## 🎬 Demo

```text
Welcome to the Number Guessing Game!
Enter a number: 50
Make a guess: 25
You were below the number!
Make a guess: 40
You were above the number!
Make a guess: 33
You were below the number!
Make a guess: 37
You got it!
You got it in 4 guesses
```
---

## 🚀 Quick Start

1. **Clone or download this repository.**
2. **Run the script:**
   ```bash
   python numberguessinggame.py
   ```
3. **Follow the prompts to play the game!**

---

## 🛠️ How It Works
- The user sets the highest number for the guessing range.
- The computer randomly selects a number between 0 and the highest number.
- The user guesses until they find the correct number.
- The game provides hints after each guess and counts the number of attempts.

---

## 📁 Project Structure
```py
numberguessinggame.py
README.md
```

---

## 🖌️ Customization

**- Change the guessing range:**
Modify the prompt or logic for different ranges.
**- Add more features:**
For example, set a maximum number of guesses, allow replay, or track high scores.

---
## 📝 License

MIT License

---
**Happy guessing! 🎉**
