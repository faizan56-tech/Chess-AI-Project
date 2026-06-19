from gui.game_window import start_game
# BFS wale function ko import kar liya
from engine.path_finder import get_knight_shortest_path

if __name__ == "__main__":
    print("--------------------------------------------------")
    print("Starting Chess Game Engine...")
    
    # --- BFS ALGORITHM TEST FOR VIVA ---
    # Misal ke tor par: (0, 1) se (7, 6) tak jane ka rasta
    start_pos = (0, 1)
    target_pos = (7, 6)
    shortest_jumps = get_knight_shortest_path(start_pos, target_pos)
    
    print(f"BFS Algorithm Test:")
    print(f"Knight ko {start_pos} se {target_pos} tak jane mein shortest {shortest_jumps} jumps lagengi.")
    print("--------------------------------------------------")
    # -----------------------------------
    
    # Game ki window open karna
    start_game()