from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)

HUMAN = "X"
AI = "O"

# Check winner
def check_winner(board, player):
    win_positions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for pos in win_positions:
        if all(board[i] == player for i in pos):
            return True
    return False


def is_full(board):
    return " " not in board


def minimax(board, is_maximizing):
    if check_winner(board, AI):
        return 1
    if check_winner(board, HUMAN):
        return -1
    if is_full(board):
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = AI
                score = minimax(board, False)
                board[i] = " "
                best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = HUMAN
                score = minimax(board, True)
                board[i] = " "
                best_score = min(score, best_score)
        return best_score


def best_move(board):
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = AI
            score = minimax(board, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    return move


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/move", methods=["POST"])
def move():
    data = request.get_json()
    board = data["board"]

    # If already finished
    if check_winner(board, HUMAN):
        return jsonify({"board": board, "status": "You Win!"})

    if check_winner(board, AI):
        return jsonify({"board": board, "status": "AI Wins!"})

    if is_full(board):
        return jsonify({"board": board, "status": "Draw!"})

    # AI move
    ai_index = best_move(board)
    if ai_index is not None:
        board[ai_index] = AI

    # Check again after AI move
    if check_winner(board, AI):
        return jsonify({"board": board, "status": "AI Wins!"})

    if is_full(board):
        return jsonify({"board": board, "status": "Draw!"})

    return jsonify({"board": board, "status": "Continue"})


if __name__ == "__main__":
    app.run(debug=True)