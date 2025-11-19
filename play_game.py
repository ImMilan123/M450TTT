#!/usr/bin/env python3
"""
Tic-Tac-Toe Game Runner
Simple CLI interface to play the game
"""

from tictactoe.board import new_board, make_move, status, winner, InvalidMove

def print_board(board):
    """Print the board in a nice format"""
    print("\n")
    print("   0 | 1 | 2")
    print("  -----------")
    print(f"   {board[0]} | {board[1]} | {board[2]}")
    print("  -----------")
    print(f"   {board[3]} | {board[4]} | {board[5]}")
    print("  -----------")
    print(f"   {board[6]} | {board[7]} | {board[8]}")
    print("\n")

def main():
    print("=" * 40)
    print("  TIC-TAC-TOE")
    print("=" * 40)
    print("\nPositions are numbered 0-8:")
    print("   0 | 1 | 2")
    print("   3 | 4 | 5")
    print("   6 | 7 | 8")
    print("\n")
    
    board = new_board()
    move_count = 0
    
    while True:
        print_board(board)
        
        current_status = status(board)
        
        if current_status == "X_WINS":
            print("🎉 X WINS! 🎉")
            break
        elif current_status == "O_WINS":
            print("🎉 O WINS! 🎉")
            break
        elif current_status == "DRAW":
            print("🤝 DRAW! 🤝")
            break
        
        # Determine current player
        player = "X" if move_count % 2 == 0 else "O"
        
        try:
            pos = input(f"Player {player}, enter position (0-8): ")
            pos = int(pos)
            board = make_move(board, pos)
            move_count += 1
        except ValueError:
            print("❌ Invalid input! Please enter a number 0-8")
        except InvalidMove as e:
            print(f"❌ Invalid move: {e}")
        except KeyboardInterrupt:
            print("\n\nGame cancelled!")
            break
    
    print("\nFinal board:")
    print_board(board)
    print("Thanks for playing!\n")

if __name__ == "__main__":
    main()

