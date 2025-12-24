import tkinter as tk
import random

WIDTH = 500
HEIGHT = 500
SPACE_SIZE = 20
SPEED = 120

class Snake:
    def __init__(self):
        self.coordinates = [[0, 0], [20, 0], [40, 0]]
        self.squares = []

        for x, y in self.coordinates:
            square = canvas.create_rectangle(
                x, y, x+SPACE_SIZE, y+SPACE_SIZE,
                fill="green"
            )
            self.squares.append(square)

class Food:
    def __init__(self):
        # ❌ ERROR: food snake ke upar bhi aa sakta hai
        x = random.randint(0, 24) * SPACE_SIZE
        y = random.randint(0, 24) * SPACE_SIZE

        self.coordinates = [x, y]

        canvas.create_oval(
            x, y, x+SPACE_SIZE, y+SPACE_SIZE,
            fill="red", tag="food"
        )

def next_turn(snake, food):
    x, y = snake.coordinates[0]

    if direction == "up":
        y -= SPACE_SIZE
    elif direction == "down":
        y += SPACE_SIZE
    elif direction == "left":
        x -= SPACE_SIZE
    elif direction == "right":
        x += SPACE_SIZE

    snake.coordinates.insert(0, [x, y])

    square = canvas.create_rectangle(
        x, y, x+SPACE_SIZE, y+SPACE_SIZE,
        fill="green"
    )
    snake.squares.insert(0, square)

    if [x, y] == food.coordinates:
        global score
        score += 1
        label.config(text=f"Score: {score}")
        canvas.delete("food")
        food = Food()
    else:
        snake.coordinates.pop()
        canvas.delete(snake.squares[-1])
        snake.squares.pop()

    # ❌ ERROR: self collision check missing
    if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
        game_over()
    else:
        window.after(SPEED, next_turn, snake, food)

def change_direction(new_dir):
    global direction
    direction = new_dir   # ❌ ERROR: opposite direction allowed

def game_over():
    canvas.delete("all")
    canvas.create_text(
        250, 250,
        text="GAME OVER",
        fill="red",
        font=("Arial", 30)
    )

# -------- WINDOW --------
window = tk.Tk()
window.title("Snake Game (With Errors)")

score = 0
direction = "right"

label = tk.Label(window, text="Score: 0", font=("Arial", 14))
label.pack()

canvas = tk.Canvas(window, bg="black", width=WIDTH, height=HEIGHT)
canvas.pack()

window.bind("<Up>", lambda e: change_direction("up"))
window.bind("<Down>", lambda e: change_direction("down"))
window.bind("<Left>", lambda e: change_direction("left"))
window.bind("<Right>", lambda e: change_direction("right"))

snake = Snake()
food = Food()

next_turn(snake, food)

window.mainloop()
