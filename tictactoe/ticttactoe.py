import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        self.buttons = [[None for _ in range(3)] for _ in range(3)]
        self.create_board()

    def create_board(self):
        for row in range(3):
            for col in range(3):
                btn = tk.Button(self.root, text="", font=('Arial', 40), width=5, height=2,
                                command=lambda r=row, c=col: self.on_click(r, c))
                btn.grid(row=row, column=col)
                self.buttons[row][col] = btn

    def on_click(self, row, col):
        if self.board[row][col] == "":
            self.board[row][col] = self.current_player
            self.buttons[row][col].config(text=self.current_player)
            if self.check_winner(self.current_player):
                messagebox.showinfo("Game Over", f"🎉 Player {self.current_player} wins!")
                self.reset_board()
            elif self.is_draw():
                messagebox.showinfo("Game Over", "It's a draw!")
                self.reset_board()
            else:
                self.current_player = "O" if self.current_player == "X" else "X"

    def check_winner(self, player):
        for i in range(3):
            if all(self.board[i][j] == player for j in range(3)): return True
            if all(self.board[j][i] == player for j in range(3)): return True
        if all(self.board[i][i] == player for i in range(3)): return True
        if all(self.board[i][2 - i] == player for i in range(3)): return True
        return False

    def is_draw(self):
        return all(self.board[row][col] != "" for row in range(3) for col in range(3))

    def reset_board(self):
        self.current_player = "X"
        self.board = [["" for _ in range(3)] for _ in range(3)]
        for row in range(3):
            for col in range(3):
                self.buttons[row][col].config(text="")

# Run the game
if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()



# # Tic Tac Toe Game

# def print_board(board):
#     print("\n")
#     for row in board:
#         print(" | ".join(row))
#         print("-" * 5)
#     print("\n")

# def check_winner(board, player):
#     # Check rows, columns, and diagonals
#     for i in range(3):
#         if all([cell == player for cell in board[i]]): return True
#         if all([board[j][i] == player for j in range(3)]): return True
#     if all([board[i][i] == player for i in range(3)]): return True
#     if all([board[i][2 - i] == player for i in range(3)]): return True
#     return False

# def is_full(board):
#     return all(cell != " " for row in board for cell in row)

# def tic_tac_toe():
#     board = [[" " for _ in range(3)] for _ in range(3)]
#     current_player = "X"

#     while True:
#         print_board(board)
#         print(f"Player {current_player}'s turn.")
        
#         try:
#             row = int(input("Enter row (0-2): "))
#             col = int(input("Enter column (0-2): "))
#         except ValueError:
#             print("Invalid input. Please enter numbers between 0 and 2.")
#             continue

#         if not (0 <= row <= 2 and 0 <= col <= 2):
#             print("Invalid position. Try again.")
#             continue

#         if board[row][col] != " ":
#             print("Cell already taken. Try again.")
#             continue

#         board[row][col] = current_player

#         if check_winner(board, current_player):
#             print_board(board)
#             print(f"🎉 Player {current_player} wins!")
#             break

#         if is_full(board):
#             print_board(board)
#             print("It's a draw!")
#             break

#         current_player = "O" if current_player == "X" else "X"

# # Run the game
# tic_tac_toe()
