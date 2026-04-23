import tkinter as tk
import random

CELL_SIZE = 20
GRID_WIDTH = 30
GRID_HEIGHT = 20
WIDTH = CELL_SIZE * GRID_WIDTH
HEIGHT = CELL_SIZE * GRID_HEIGHT
INITIAL_SPEED = 120

class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title("贪吃蛇")
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#111")
        self.canvas.pack()
        self.root.bind("<KeyPress>", self.on_key_press)
        self.reset()

    def reset(self):
        self.running = True
        self.score = 0
        self.speed = INITIAL_SPEED
        cx, cy = GRID_WIDTH // 2, GRID_HEIGHT // 2
        self.snake = [(cx, cy), (cx - 1, cy), (cx - 2, cy)]
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.food = self.random_food()
        self.draw()
        self.loop()

    def random_food(self):
        while True:
            pos = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
            if pos not in self.snake:
                return pos

    def on_key_press(self, event):
        key = event.keysym.lower()
        dir_map = {
            "up": (0, -1), "w": (0, -1),
            "down": (0, 1), "s": (0, 1),
            "left": (-1, 0), "a": (-1, 0),
            "right": (1, 0), "d": (1, 0),
        }

        if not self.running and key == "r":
            self.canvas.delete("all")
            self.reset()
            return

        if key in dir_map:
            nd = dir_map[key]
            if (nd[0] != -self.direction[0]) or (nd[1] != -self.direction[1]):
                self.next_direction = nd

    def loop(self):
        if not self.running:
            return

        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        x, y = new_head
        hit_wall = x < 0 or x >= GRID_WIDTH or y < 0 or y >= GRID_HEIGHT
        hit_self = new_head in self.snake

        if hit_wall or hit_self:
            self.running = False
            self.draw_game_over()
            return

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 1
            self.food = self.random_food()
            if self.speed > 60:
                self.speed -= 2
        else:
            self.snake.pop()

        self.draw()
        self.root.after(self.speed, self.loop)

    def draw_cell(self, x, y, color):
        x1 = x * CELL_SIZE
        y1 = y * CELL_SIZE
        x2 = x1 + CELL_SIZE
        y2 = y1 + CELL_SIZE
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="#1e1e1e")

    def draw(self):
        self.canvas.delete("all")
        self.canvas.create_text(60, 15, text=f"分数: {self.score}", fill="#ddd", font=("Consolas", 12))

        fx, fy = self.food
        self.draw_cell(fx, fy, "#ef4444")

        for i, (x, y) in enumerate(self.snake):
            color = "#22c55e" if i == 0 else "#16a34a"
            self.draw_cell(x, y, color)

    def draw_game_over(self):
        self.draw()
        self.canvas.create_rectangle(0, HEIGHT // 2 - 45, WIDTH, HEIGHT // 2 + 45, fill="#000", stipple="gray50")
        self.canvas.create_text(WIDTH // 2, HEIGHT // 2 - 12, text="游戏结束", fill="#f8fafc", font=("微软雅黑", 20, "bold"))
        self.canvas.create_text(
            WIDTH // 2,
            HEIGHT // 2 + 18,
            text=f"最终分数: {self.score}   按 R 重新开始",
            fill="#e2e8f0",
            font=("Consolas", 12)
        )

if __name__ == "__main__":
    root = tk.Tk()
    game = SnakeGame(root)
    root.resizable(False, False)
    root.mainloop()
