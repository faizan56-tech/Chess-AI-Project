# Chess Game with AI Opponent

I built this chess game as a personal project to explore how classic AI algorithms actually behave in a real game environment. The goal wasn't just to make something that works — I wanted to understand *why* certain moves get chosen and how pruning changes the search speed in practice.

The game is written in Python with Pygame handling the visuals. Everything from legal move generation to checkmate detection is implemented from scratch.

---

## What's Inside

**Full chess rules** — all six piece types move correctly, including edge cases like castling and en passant. The engine filters out any move that would leave your own king in check.

**Minimax with Alpha-Beta Pruning** — this is the core of the AI. It looks several moves ahead, weighs positions, and picks the move that's hardest for the opponent to counter. Alpha-Beta cuts branches that can't possibly affect the outcome, which makes the search significantly faster without changing the result.

**Knight pathfinding via BFS** — I added a separate mode where you can ask: *what's the minimum number of moves for a knight to reach a given square?* BFS handles this naturally since it explores moves level by level and finds the shortest path first.

**DFS in the game tree** — the minimax recursion itself is essentially a depth-first traversal. Each call dives deep into one line of play before backtracking, which keeps memory usage low compared to expanding everything at once.

---

## Algorithms and Why I Used Them

| Algorithm | Where it's used | Why this one |
|---|---|---|
| Minimax | AI move selection | Handles adversarial decisions naturally — one player maximizes, the other minimizes |
| Alpha-Beta Pruning | Minimax optimization | Eliminates branches that can't beat already-found options; same result, much faster |
| BFS | Knight shortest path | Guarantees shortest path when all edge weights are equal (one move = one step) |
| DFS | Game tree traversal | Implicit in the recursive minimax structure; low memory footprint |

---

## Tech Stack

- **Python 3.x**
- **Pygame** — handles the board rendering, piece sprites, and mouse input

---

## Running It Locally

```bash
# 1. Clone the repo
git clone https://github.com/your-username/chess-ai.git
cd chess-ai

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the game
python main.py
```

---

## How to Play

- Click a piece to select it — valid squares will highlight
- Click a highlighted square to move
- The AI responds automatically after your move
- If you want to see the knight pathfinder, trigger it from the menu (details in the docs)

---

## What I Learned

The biggest surprise was how much Alpha-Beta pruning actually matters in practice. At depth 4, the unpruned minimax was evaluating roughly 8x more nodes than the pruned version — you can feel the difference in response time. BFS for the knight problem was almost trivially simple by comparison, but it was a good reminder of how algorithm choice should match the problem structure, not just what you already know.