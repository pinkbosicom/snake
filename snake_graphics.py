import random
import tkinter as tk

WIDTH = 20
HEIGHT = 20
CELL = 25
SPEED = 180

root = tk.Tk()
root.title("Snake")
root.resizable(False, False)

canvas = tk.Canvas(root, width=WIDTH * CELL, height=HEIGHT * CELL, bg='black')
canvas.pack()

snake = [[WIDTH // 2, HEIGHT // 2], [WIDTH // 2 - 1, HEIGHT // 2], [WIDTH // 2 - 2, HEIGHT // 2]]
direction = (1, 0)
food = None
score = 0
running = False
menu_visible = True
paused = False


def spawn_food():
    global food
    while True:
        food = [random.randint(0, WIDTH - 1), random.randint(0, HEIGHT - 1)]
        if food not in snake:
            break


spawn_food()



def draw_menu():
    canvas.delete("all")
    canvas.create_rectangle(0, 0, WIDTH * CELL, HEIGHT * CELL, fill='black')

    canvas.create_rectangle(2 * CELL, 2 * CELL, (WIDTH - 2) * CELL, (HEIGHT - 2) * CELL,
                            fill='#111822', outline='#2ecc71', width=2)

    canvas.create_text(WIDTH * CELL // 2, HEIGHT * CELL // 2 - 45,
                       text="🐍 SNAKE 🐍", fill='#7CFC00', font=('Arial', 20, 'bold'))
    canvas.create_text(WIDTH * CELL // 2, HEIGHT * CELL // 2 - 10,
                       text="Press ENTER to start", fill='white', font=('Arial', 13, 'bold'))
    canvas.create_text(WIDTH * CELL // 2, HEIGHT * CELL // 2 + 20,
                       text="Eat the red food", fill='#ffd166', font=('Arial', 11))
    canvas.create_text(WIDTH * CELL // 2, HEIGHT * CELL // 2 + 45,
                       text="Avoid walls and yourself", fill='#cfe8ff', font=('Arial', 11))
    canvas.create_text(WIDTH * CELL // 2, HEIGHT * CELL // 2 + 70,
                       text="Controls: W A S D or Arrow keys", fill='lightgray', font=('Arial', 10))
    canvas.create_text(WIDTH * CELL // 2, HEIGHT * CELL // 2 + 95,
                       text="Press SPACE to pause", fill='#9bf6ff', font=('Arial', 10))


def draw():
    canvas.delete("all")

    for x in range(WIDTH):
        for y in range(HEIGHT):
            canvas.create_rectangle(x * CELL, y * CELL, (x + 1) * CELL, (y + 1) * CELL,
                                    fill='black', outline='gray')

    for x, y in snake:
        canvas.create_rectangle(x * CELL, y * CELL, (x + 1) * CELL, (y + 1) * CELL,
                                fill='lime', outline='darkgreen')

    fx, fy = food
    canvas.create_oval(fx * CELL, fy * CELL, (fx + 1) * CELL, (fy + 1) * CELL,
                       fill='red', outline='darkred')

    canvas.create_text(10, 5, text=f"Score: {score}", anchor='nw', fill='white', font=('Arial', 12))
    if paused:
        canvas.create_text(WIDTH * CELL // 2, HEIGHT * CELL // 2,
                           text="PAUSED", fill='yellow', font=('Arial', 18, 'bold'))
    if not running and not menu_visible:
        canvas.create_text(WIDTH * CELL // 2, HEIGHT * CELL // 2 - 10,
                           text="GAME OVER", fill='red', font=('Arial', 18, 'bold'))
        canvas.create_text(WIDTH * CELL // 2, HEIGHT * CELL // 2 + 25,
                           text="Press R to restart", fill='white', font=('Arial', 11))


def change_direction(new_dir):
    global direction
    if (new_dir[0], new_dir[1]) != (-direction[0], -direction[1]):
        direction = new_dir


def start_game():
    global snake, direction, score, running, menu_visible, paused
    snake = [[WIDTH // 2, HEIGHT // 2], [WIDTH // 2 - 1, HEIGHT // 2], [WIDTH // 2 - 2, HEIGHT // 2]]
    direction = (1, 0)
    score = 0
    running = True
    menu_visible = False
    paused = False
    spawn_food()
    draw()
    move()


def toggle_pause():
    global paused
    if menu_visible or not running:
        return
    paused = not paused
    draw()
    if not paused:
        move()


def move():
    global snake, direction, score, running, menu_visible

    if menu_visible:
        return

    if not running or paused:
        return

    head_x = snake[0][0] + direction[0]
    head_y = snake[0][1] + direction[1]

    if head_x < 0 or head_x >= WIDTH or head_y < 0 or head_y >= HEIGHT or [head_x, head_y] in snake:
        running = False
        draw()
        return

    snake.insert(0, [head_x, head_y])

    if [head_x, head_y] == food:
        score += 10
        spawn_food()
    else:
        snake.pop()

    draw()
    root.after(SPEED, move)


def key_name(event):
    raw = (getattr(event, 'char', '') or '').lower()
    keysym = (getattr(event, 'keysym', '') or '').lower()
    return raw if raw else keysym


def on_key(event):
    key = key_name(event)

    if menu_visible and key in ('return', 'kp_enter', 'enter', '\r', '\n'):
        start_game()
        return

    if key in ('space', ' ') or key == 'space':
        toggle_pause()
        return

    if key in ('r', 'к') and not running and not menu_visible:
        start_game()
        return

    if key in ('w', 'ц', 'up'):
        change_direction((0, -1))
    elif key in ('s', 'і', 'down'):
        change_direction((0, 1))
    elif key in ('a', 'ф', 'left'):
        change_direction((-1, 0))
    elif key in ('d', 'в', 'right'):
        change_direction((1, 0))


root.bind('<KeyPress>', on_key)


draw_menu()
root.mainloop()
