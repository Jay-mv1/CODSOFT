import math
import streamlit as st

# Set up page configuration
st.set_page_config(page_title="Unbeatable Tic-Tac-Toe AI", page_icon="❌", layout="centered")

st.title("❌ Unbeatable Tic-Tac-Toe AI ⭕")
st.write("Powered by the Minimax Algorithm. Try your best to beat it (Spoiler: You can't!).")

# --- INITIALIZE GAME STATE ---
if "board" not in st.session_state:
    st.session_state.board = ["" for _ in range(9)]  # 3x3 flat array
if "winner" not in st.session_state:
    st.session_state.winner = None

# --- CORE GAME LOGIC FUNCTIONS ---
def check_winner(board):
    """Returns 'O' (AI), 'X' (Human), 'Draw', or None."""
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]              # Diagonals
    ]
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] != "":
            return board[condition[0]]
    if "" not in board:
        return "Draw"
    return None

# --- MINIMAX ALGORITHM ENGINE ---
def minimax(board, depth, is_maximizing):
    """Simulates games recursively to evaluate board scores."""
    score = check_winner(board)
    if score == "O": return 10 - depth  # AI wins (prefer faster wins)
    if score == "X": return depth - 10  # Human wins (prefer delaying loss)
    if score == "Draw": return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == "":
                board[i] = "O"
                eval_score = minimax(board, depth + 1, False)
                board[i] = ""  # Undo move
                best_score = max(best_score, eval_score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == "":
                board[i] = "X"
                eval_score = minimax(board, depth + 1, True)
                board[i] = ""  # Undo move
                best_score = min(best_score, eval_score)
        return best_score

def find_best_move(board):
    """Finds the optimal square for the AI player ('O')."""
    best_score = -math.inf
    move = -1
    for i in range(9):
        if board[i] == "":
            board[i] = "O"
            move_score = minimax(board, 0, False)
            board[i] = ""  # Undo move
            if move_score > best_score:
                best_score = move_score
                move = i
    return move

# --- HANDLE PLAYER MOVE ---
def make_move(index):
    if st.session_state.board[index] == "" and st.session_state.winner is None:
        # 1. Human Move
        st.session_state.board[index] = "X"
        
        # 2. Check if Human won or drew
        status = check_winner(st.session_state.board)
        if status:
            st.session_state.winner = status
            return

        # 3. AI Move (Using Minimax)
        ai_move = find_best_move(st.session_state.board)
        if ai_move != -1:
            st.session_state.board[ai_move] = "O"
            
        # 4. Check if AI won or drew
        status = check_winner(st.session_state.board)
        if status:
            st.session_state.winner = status

def reset_game():
    st.session_state.board = ["" for _ in range(9)]
    st.session_state.winner = None

# --- UI DESIGN RENDERING ---
# Custom CSS for perfect square grid buttons with centered emojis
st.markdown("""
    <style>
    div.stButton > button {
        font-size: 40px !important; /* Slightly adjusted to fit safely inside 100px */
        font-weight: bold !important;
        background-color: #262730 !important;
        color: #ffffff !important;
        height: 100px !important;
        width: 100px !important;
        margin: 5px auto !important;
        border-radius: 10px !important;
        border: 2px solid #4A90E2 !important;
        
        /* MAGIC TRIO: This forces the emoji to stay exactly centered and fit */
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
        padding: 0px !important; /* Removes default inner margins that push text down */
    }
    
    /* Hover effect */
    div.stButton > button:hover {
        border-color: #ff4b4b !important;
    }
    </style>
""", unsafe_allow_html=True)

# Render the 3x3 interactive grid
cols = st.columns(3)
for row in range(3):
    for col in range(3):
        idx = row * 3 + col
        cell_value = st.session_state.board[idx]
        
        # Map raw text values to big beautiful emojis for display
        if cell_value == "X":
            button_label = "❌"
        elif cell_value == "O":
            button_label = "⭕"
        else:
            button_label = " " # Empty space if unplayed
        
        with cols[col]:
            st.button(
                button_label, 
                key=f"btn_{idx}", 
                on_click=make_move, 
                args=(idx,),
                disabled=(cell_value != "" or st.session_state.winner is not None)
            )

# Render Game Over Status
if st.session_state.winner:
    st.write("---")
    if st.session_state.winner == "Draw":
        st.info("🤝 It's a perfect tie game! Well played.")
    elif st.session_state.winner == "O":
        st.error("🤖 The AI wins! Absolute mathematical perfection.")
    else:
        st.success("🎉 You won?! (This statement should technically be unreachable code).")

# Reset Button
st.write("")
st.button("🔄 Reset Board", on_click=reset_game)