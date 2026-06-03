import random
import os
import time
import msvcrt

# Налаштування гри
WIDTH = 20
HEIGHT = 10
SPEED = 0.25

# Змійка: список координат [x, y]
snake = [[WIDTH // 2, HEIGHT // 2]]
direction = [1, 0]  # Рухається вправо
score = 0
game_over = False


def spawn_food():
    """Створити їжу в вільній клітинці."""
    global food
    while True:
        food = [random.randint(0, WIDTH - 1), random.randint(0, HEIGHT - 1)]
        if food not in snake:
            return


food = [0, 0]
spawn_food()

def clear_screen():
    """Очистити екран терміналу"""
    os.system('cls' if os.name == 'nt' else 'clear')

def draw_game():
    """Намалювати ігрове поле"""
    clear_screen()
    
    # Верхня межа
    print("+" + "-" * WIDTH + "+")
    
    # Основне поле
    for y in range(HEIGHT):
        row = "|"
        for x in range(WIDTH):
            if [x, y] == snake[0]:
                row += "O"  # Голова змійки
            elif [x, y] in snake:
                row += "o"  # Тіло змійки
            elif [x, y] == food:
                row += "*"  # Їжа
            else:
                row += " "
        row += "|"
        print(row)
    
    # Нижня межа
    print("+" + "-" * WIDTH + "+")
    print(f"Очки: {score}")
    print("Натисни Ctrl+C, щоб вийти")

def read_input():
    """Прочитати натиснуту клавішу і змінити напрямок."""
    if msvcrt.kbhit():
        key = msvcrt.getwch().lower()
        if key in ('w', 'ц'):
            change_direction([0, -1])
        elif key in ('s', 'і'):
            change_direction([0, 1])
        elif key in ('a', 'ф'):
            change_direction([-1, 0])
        elif key in ('d', 'в'):
            change_direction([1, 0])
        elif key in ('q', 'й'):
            raise KeyboardInterrupt


def change_direction(new_direction):
    """Змінити напрямок, якщо це не протилежний рух."""
    global direction
    if not (new_direction[0] == -direction[0] and new_direction[1] == -direction[1]):
        direction = new_direction


def update_game():
    """Оновити стан гри"""
    global game_over, score, food, snake, direction
    
    # Нова голова
    new_head = [snake[0][0] + direction[0], snake[0][1] + direction[1]]
    
    # Перевірка зіткнення зі стіною
    if (new_head[0] < 0 or new_head[0] >= WIDTH or 
        new_head[1] < 0 or new_head[1] >= HEIGHT):
        game_over = True
        return
    
    # Перевірка зіткнення з собою
    if new_head in snake:
        game_over = True
        return
    
    # Додати нову голову
    snake.insert(0, new_head)
    
    # Перевірка, чи з'їла їжу
    if new_head == food:
        score += 10
        spawn_food()
    else:
        snake.pop()  # Видалити хвіст

# Основний цикл гри
print("🐍 ЗМІЙКА 🐍")
print("Гра починається...")
time.sleep(2)

last_time = time.time()

try:
    while not game_over:
        draw_game()
        
        # Контроль швидкості
        current_time = time.time()
        if current_time - last_time < SPEED:
            time.sleep(0.05)
            continue
        
        last_time = current_time
        
        read_input()

        # Оновити гру
        update_game()
    
    # Гра закінчена
    draw_game()
    print(f"🎮 ГІРА ЗАКІНЧЕНА! Ваш рахунок: {score}")

except KeyboardInterrupt:
    print("\n\nГра перервана.")