import random
import tkinter as tk


CELL_SIZE = 20
GRID_WIDTH = 24
GRID_HEIGHT = 24
UPDATE_DELAY_MS = 120

BACKGROUND_COLOR = "#111827"
SNAKE_COLOR = "#22c55e"
HEAD_COLOR = "#16a34a"
FOOD_COLOR = "#ef4444"
TEXT_COLOR = "#f9fafb"
GRID_COLOR = "#1f2937"


class SnakeGame:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Snake")
        self.root.resizable(False, False)

        self.score_var = tk.StringVar()
        self.message_var = tk.StringVar(value="Use arrow keys to move")

        top_bar = tk.Frame(root, bg=BACKGROUND_COLOR, padx=10, pady=8)
        top_bar.pack(fill="x")

        tk.Label(
            top_bar,
            textvariable=self.score_var,
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR,
            font=("Arial", 12, "bold"),
        ).pack(side="left")

        tk.Label(
            top_bar,
            textvariable=self.message_var,
            bg=BACKGROUND_COLOR,
            fg=TEXT_COLOR,
            font=("Arial", 10),
        ).pack(side="right")

        canvas_width = GRID_WIDTH * CELL_SIZE
        canvas_height = GRID_HEIGHT * CELL_SIZE
        self.canvas = tk.Canvas(
            root,
            width=canvas_width,
            height=canvas_height,
            bg=BACKGROUND_COLOR,
            highlightthickness=0,
        )
        self.canvas.pack()

        self.root.bind("<Up>", lambda event: self.set_direction(0, -1))
        self.root.bind("<Down>", lambda event: self.set_direction(0, 1))
        self.root.bind("<Left>", lambda event: self.set_direction(-1, 0))
        self.root.bind("<Right>", lambda event: self.set_direction(1, 0))
        self.root.bind("<space>", lambda event: self.restart())

        self.after_id = None
        self.restart()

    def restart(self) -> None:
        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

        center_x = GRID_WIDTH // 2
        center_y = GRID_HEIGHT // 2
        self.snake = [
            (center_x, center_y),
            (center_x - 1, center_y),
            (center_x - 2, center_y),
        ]
        self.direction = (1, 0)
        self.next_direction = (1, 0)
        self.game_over = False
        self.score = 0
        self.food = self.spawn_food()
        self.update_score()
        self.message_var.set("Use arrow keys to move")
        self.draw()
        self.schedule_next_tick()

    def update_score(self) -> None:
        self.score_var.set(f"Score: {self.score}")

    def set_direction(self, dx: int, dy: int) -> None:
        if self.game_over:
            return

        current_dx, current_dy = self.direction
        if (dx, dy) == (-current_dx, -current_dy):
            return
        self.next_direction = (dx, dy)
        self.message_var.set("")

    def spawn_food(self) -> tuple[int, int]:
        empty_cells = [
            (x, y)
            for x in range(GRID_WIDTH)
            for y in range(GRID_HEIGHT)
            if (x, y) not in self.snake
        ]
        return random.choice(empty_cells)

    def schedule_next_tick(self) -> None:
        self.after_id = self.root.after(UPDATE_DELAY_MS, self.tick)

    def tick(self) -> None:
        if self.game_over:
            return

        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        hit_wall = not (0 <= new_head[0] < GRID_WIDTH and 0 <= new_head[1] < GRID_HEIGHT)
        hit_self = new_head in self.snake
        if hit_wall or hit_self:
            self.end_game()
            return

        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 1
            self.update_score()
            if len(self.snake) == GRID_WIDTH * GRID_HEIGHT:
                self.end_game(win=True)
                return
            self.food = self.spawn_food()
        else:
            self.snake.pop()

        self.draw()
        self.schedule_next_tick()

    def end_game(self, win: bool = False) -> None:
        self.game_over = True
        self.draw()
        if win:
            self.message_var.set("You win! Press Space to play again")
        else:
            self.message_var.set("Game over. Press Space to restart")

    def draw(self) -> None:
        self.canvas.delete("all")
        self.draw_grid()
        self.draw_food()
        self.draw_snake()

        if self.game_over:
            self.canvas.create_rectangle(
                50,
                180,
                GRID_WIDTH * CELL_SIZE - 50,
                300,
                fill="#000000",
                outline="",
                stipple="gray50",
            )
            self.canvas.create_text(
                GRID_WIDTH * CELL_SIZE // 2,
                220,
                text="You win!" if len(self.snake) == GRID_WIDTH * GRID_HEIGHT else "Game Over",
                fill=TEXT_COLOR,
                font=("Arial", 22, "bold"),
            )
            self.canvas.create_text(
                GRID_WIDTH * CELL_SIZE // 2,
                260,
                text="Press Space to restart",
                fill=TEXT_COLOR,
                font=("Arial", 12),
            )

    def draw_grid(self) -> None:
        width = GRID_WIDTH * CELL_SIZE
        height = GRID_HEIGHT * CELL_SIZE
        for x in range(0, width, CELL_SIZE):
            self.canvas.create_line(x, 0, x, height, fill=GRID_COLOR)
        for y in range(0, height, CELL_SIZE):
            self.canvas.create_line(0, y, width, y, fill=GRID_COLOR)

    def draw_snake(self) -> None:
        for index, (x, y) in enumerate(self.snake):
            color = HEAD_COLOR if index == 0 else SNAKE_COLOR
            self.draw_cell(x, y, color)

    def draw_food(self) -> None:
        self.draw_cell(self.food[0], self.food[1], FOOD_COLOR)

    def draw_cell(self, x: int, y: int, color: str) -> None:
        padding = 2
        x1 = x * CELL_SIZE + padding
        y1 = y * CELL_SIZE + padding
        x2 = (x + 1) * CELL_SIZE - padding
        y2 = (y + 1) * CELL_SIZE - padding
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="")


def main() -> None:
    root = tk.Tk()
    root.configure(bg=BACKGROUND_COLOR)
    SnakeGame(root)
    root.mainloop()


if __name__ == "__main__":
    main()
