import random

# Har piece ki value (Points)
piece_score = {"K": 0, "Q": 90, "R": 50, "B": 30, "N": 30, "P": 10}
CHECKMATE = 100000
STALEMATE = 0
DEPTH = 2 # AI kitni chaal aage sochegi (DFS depth)

def find_best_move(gs, valid_moves):
    """
    Yeh function GUI se call hoga. Yeh best move dhoond kar return karega.
    """
    global next_move
    next_move = None
    random.shuffle(valid_moves) # Moves ko mix kar diya taake AI har dafa same na khele
    # MinMax function ko call kiya jo internally DFS use karta hai
    find_move_minmax(gs, valid_moves, DEPTH, float('-inf'), float('inf'), gs.whiteToMove)
    
    # Agar kisi wajah se move na milay toh random chal do
    if next_move is None:
        next_move = random.choice(valid_moves)
    return next_move

def find_move_minmax(gs, valid_moves, depth, alpha, beta, whiteToMove):
    """
    Min-Max Algorithm with Alpha-Beta Pruning. (DFS traversal)
    """
    global next_move
    if depth == 0 or gs.checkMate or gs.staleMate:
        return score_board(gs)

    if whiteToMove:
        max_score = float('-inf')
        for move in valid_moves:
            gs.make_move(move)
            next_moves = gs.get_valid_moves()
            score = find_move_minmax(gs, next_moves, depth - 1, alpha, beta, False)
            gs.undo_move()
            
            if score > max_score:
                max_score = score
                if depth == DEPTH:
                    next_move = move
            
            # Alpha-Beta Pruning
            alpha = max(alpha, max_score)
            if beta <= alpha:
                break
        return max_score
    else:
        min_score = float('inf')
        for move in valid_moves:
            gs.make_move(move)
            next_moves = gs.get_valid_moves()
            score = find_move_minmax(gs, next_moves, depth - 1, alpha, beta, True)
            gs.undo_move()
            
            if score < min_score:
                min_score = score
                if depth == DEPTH:
                    next_move = move
                    
            # Alpha-Beta Pruning
            beta = min(beta, min_score)
            if beta <= alpha:
                break
        return min_score

def score_board(gs):
    """
    Yeh function board ko evaluate karta hai ke kis ka faida ho raha hai.
    """
    if gs.checkMate:
        if gs.whiteToMove:
            return -CHECKMATE # Black jeet gaya
        else:
            return CHECKMATE # White jeet gaya
    elif gs.staleMate:
        return STALEMATE

    score = 0
    for row in gs.board:
        for square in row:
            if square[0] == 'w':
                score += piece_score[square[1]]
            elif square[0] == 'b':
                score -= piece_score[square[1]]
    return score