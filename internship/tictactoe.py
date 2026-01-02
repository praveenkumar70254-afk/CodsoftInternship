import math

# Board positions: 0-8
board = [" " for _ in range(9)]

HUMAN = "X"
AI = "O"

def print_board():
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()

def available_moves():
    return [i for i in range(9) if board[i] == " "]

def winner(player):
    win_combos = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    return any(all(board[i] == player for i in combo) for combo in win_combos)

def is_draw():
    return " " not in board

def minimax(is_ai):
    if winner(AI):
        return 1
    if winner(HUMAN):
        return -1
    if is_draw():
        return 0

    if is_ai:
        best = -math.inf
        for move in available_moves():
            board[move] = AI
            score = minimax(False)
            board[move] = " "
            best = max(best, score)
        return best
    else:
        best = math.inf
        for move in available_moves():
            board[move] = HUMAN
            score = minimax(True)
            board[move] = " "
            best = min(best, score)
        return best

def ai_move():
    best_score = -math.inf
    best_move = None
    for move in available_moves():
        board[move] = AI
        score = minimax(False)
        board[move] = " "
        if score > best_score:
            best_score = score
            best_move = move
    board[best_move] = AI

def human_move():
    while True:
        try:
            move = int(input("Enter your move (0-8): "))
            if move in available_moves():
                board[move] = HUMAN
                break
            else:
                print("Invalid move!")
        except:
            print("Enter a number between 0 and 8")

def main():
    print("TIC-TAC-TOE AI (You = X, AI = O)")
    print("Board positions are numbered 0 to 8")
    print_board()

    while True:
        human_move()
        print_board()
        if winner(HUMAN):
            print("🎉 You win!")
            break
        if is_draw():
            print("🤝 It's a draw!")
            break

        print("AI is thinking...")
        ai_move()
        print_board()
        if winner(AI):
            print("🤖 AI wins!")
            break
        if is_draw():
            print("🤝 It's a draw!")
            break

main()