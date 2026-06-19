from collections import deque

def get_knight_shortest_path(start, target):
    """
    BFS Algorithm: Ghoray (Knight) ka shortest path dhoondne ke liye.
    start aur target dono tuples hain, e.g., (0, 1) aur (7, 6)
    """
    # Knight ki 8 possible moves ('L' shape)
    directions = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]
    
    # BFS Queue: isme hum (row, column, distance) save karenge
    queue = deque([(start[0], start[1], 0)])
    
    # Visited set taake hum ek hi dabbe par baar baar na jayen
    visited = set()
    visited.add(start)
    
    while queue:
        r, c, dist = queue.popleft() # Queue mein se pehla item nikala
        
        # Base Case: Agar target par pohnch gaye toh distance return kar do
        if (r, c) == target:
            return dist
            
        # Saari 8 directions check karo (Level by Level - yahi BFS ki khasiyat hai)
        for d in directions:
            next_r = r + d[0]
            next_c = c + d[1]
            
            # Agar move board ke andar hai aur pehle visit nahi ki
            if 0 <= next_r < 8 and 0 <= next_c < 8 and (next_r, next_c) not in visited:
                visited.add((next_r, next_c))
                queue.append((next_r, next_c, dist + 1)) # Naya dabba queue mein daal do
                
    return -1