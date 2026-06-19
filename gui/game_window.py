import pygame
import sys
import os
from engine.chess_board import GameState, Move 
# NAYA: AI function ko import kar liya
from engine.ai_minimax import find_best_move 

WIDTH = 512
HEIGHT = 512
DIMENSION = 8
SQ_SIZE = WIDTH // DIMENSION
COLORS = [pygame.Color("lightgray"), pygame.Color("darkgray")]

IMAGES = {}

def load_images():
    pieces = ['wP', 'wR', 'wN', 'wB', 'wK', 'wQ', 'bP', 'bR', 'bN', 'bB', 'bK', 'bQ']
    for piece in pieces:
        image_path = os.path.join("assets", piece + ".png")
        try:
            image = pygame.image.load(image_path)
            IMAGES[piece] = pygame.transform.scale(image, (SQ_SIZE, SQ_SIZE))
        except Exception as e:
            print(f"Error: {piece}.png nahi mili! Check karein ke naam sahi hai aur assets folder mein hai.")

def draw_game_state(screen, gs):
    draw_board(screen)       
    draw_pieces(screen, gs.board) 

def draw_board(screen):
    for row in range(DIMENSION):
        for col in range(DIMENSION):
            color = COLORS[(row + col) % 2]
            rect = pygame.Rect(col * SQ_SIZE, row * SQ_SIZE, SQ_SIZE, SQ_SIZE)
            pygame.draw.rect(screen, color, rect)

def draw_pieces(screen, board):
    for row in range(DIMENSION):
        for col in range(DIMENSION):
            piece = board[row][col]
            if piece != "--": 
                screen.blit(IMAGES[piece], pygame.Rect(col * SQ_SIZE, row * SQ_SIZE, SQ_SIZE, SQ_SIZE))

def start_game():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Chess AI - MinMax, BFS, DFS")
    
    gs = GameState() 
    valid_moves = gs.get_valid_moves() 
    move_made = False 
    
    load_images()    
    
    running = True
    sqSelected = () 
    playerClicks = [] 

    # --- NAYI LOGIC: Kon Insaan hai aur kon AI? ---
    playerOne = True  # True ka matlab Insaan White khelega
    playerTwo = False # False ka matlab AI Black khelega
    # ----------------------------------------------

    while running:
        # Pata karo ke kya abhi insaan ki bari hai?
        humanTurn = (gs.whiteToMove and playerOne) or (not gs.whiteToMove and playerTwo)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            # INSAAN KI CHAAL (Mouse Click)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if humanTurn: # Sirf tab click kaam kare jab insaan ki bari ho
                    location = pygame.mouse.get_pos() 
                    col = location[0] // SQ_SIZE      
                    row = location[1] // SQ_SIZE      
                    
                    if sqSelected == (row, col): 
                        sqSelected = ()
                        playerClicks = []
                    else:
                        sqSelected = (row, col)
                        playerClicks.append(sqSelected)
                    
                    if len(playerClicks) == 2: 
                        move = Move(playerClicks[0], playerClicks[1], gs.board)
                        for i in range(len(valid_moves)):
                            if move == valid_moves[i]:
                                gs.make_move(valid_moves[i])
                                move_made = True
                                sqSelected = () 
                                playerClicks = []
                        
                        if not move_made: 
                            playerClicks = [sqSelected]
        
        # --- COMPUTER (AI) KI CHAAL ---
        if not humanTurn and not gs.checkMate and not gs.staleMate:
            # AI apna best move calculate karegi (Min-Max DFS use kar ke)
            ai_move = find_best_move(gs, valid_moves)
            if ai_move is None:
                ai_move = find_best_move(gs, valid_moves)
            
            gs.make_move(ai_move)
            move_made = True
        # ------------------------------

        if move_made:
            valid_moves = gs.get_valid_moves()
            move_made = False
            
        draw_game_state(screen, gs)
        pygame.display.flip() 
    
    pygame.quit()
    sys.exit()