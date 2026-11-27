
import random
import pygame

# ============================================================
# PART 1: GAME SETTINGS
# ============================================================
GAME_TITLE = "SNAKE MUKBANG"
CELL_SIZE = 25
GRID_WIDTH = 24
GRID_HEIGHT = 18
SPEED = 8
START_LENGTH = 3
POINTS_PER_FOOD = 10
GROW_PER_FOOD = 1
WALLS_KILL = True

BACKGROUND_COLOR = (245, 245, 220)
GRID_COLOR = (32, 38, 56)
SNAKE_COLOR = (32, 42, 68)
HEAD_COLOR = (69, 87, 133)
FOOD_COLOR = (235, 80, 80)
TEXT_COLOR = (0, 0, 0)
ROCK_COLOR = (0, 0, 0)
ROCKS = [(6, 5), (7, 5), (8, 5), (15, 12), (16, 12), (17, 12)]  # Example rock positions

# ============================================================
# PART 2: SETUP
# ============================================================
pygame.init()

WIDTH = CELL_SIZE * GRID_WIDTH
HEIGHT = CELL_SIZE * GRID_HEIGHT

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(GAME_TITLE)

clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

# ============================================================
# PART 3: FUNCTIONS
# ============================================================

def new_game():
    start_x = GRID_WIDTH // 2
    start_y = GRID_HEIGHT // 2
    snake = []
    for i in range(START_LENGTH):
        snake.append((start_x - i, start_y))
    direction = (1, 0)
    food = place_food(snake)
    return snake, direction, food, 0, 0


def place_food(snake):
    """Pick a random empty square for the food."""
    while True:
        spot = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
        if spot not in snake and spot not in ROCKS:  # Ensure food is not placed on rocks
            return spot


def draw_square(position, color):
    """Draw one grid square at (x, y) grid position."""
    x, y = position
    rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
    pygame.draw.rect(screen, color, rect, border_radius=5)

def draw_text(text, y):
    """Draw text centered across the screen at height y."""
    image = font.render(text, True, TEXT_COLOR)
    screen.blit(image, (WIDTH // 2 - image.get_width() // 2, y))

def draw_game(snake, food, score):
    """Draw the background, grid, food, snake and score."""
    screen.fill(BACKGROUND_COLOR)
    for x in range(0, WIDTH, CELL_SIZE):                 # grid lines
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))
    draw_square(food, FOOD_COLOR)
    for rock in ROCKS:
        draw_square(rock, ROCK_COLOR)
    for part in snake[1:]:
        draw_square(part, SNAKE_COLOR)
    draw_square(snake[0], HEAD_COLOR)
    draw_text("Score: " + str(score), 10)


# ============================================================
# PART 4: THE GAME LOOP  (events -> update -> draw)
# ============================================================

snake, direction, food, score, grow = new_game()
paused = False
running = True
game_over = False
high_score = 0

while running:

    # --------------------------------------------------------
    # 1. EVENTS: read the keyboard
    # --------------------------------------------------------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if game_over:
                if event.key == pygame.K_r:                  # R = play again
                    snake, direction, food, score, grow = new_game()
                    game_over = False
                elif event.key == pygame.K_q:                # Q = quit
                    running = False
            # The "!=" checks stop the snake from turning back into itself
            elif event.key == pygame.K_UP and direction != (0, 1):
                direction = (0, -1)
            elif event.key == pygame.K_DOWN and direction != (0, -1):
                direction = (0, 1)
            elif event.key == pygame.K_LEFT and direction != (1, 0):
                direction = (-1, 0)
            elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                direction = (1, 0)

    # --------------------------------------------------------
    # 2. UPDATE: move the snake and check what happened
    # --------------------------------------------------------
    if not game_over:
        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])

        if WALLS_KILL:
            if new_head[0] < 0 or new_head[0] >= GRID_WIDTH or new_head[1] < 0 or new_head[1] >= GRID_HEIGHT:
                game_over = True
        else:                                                # wrap around
            new_head = (new_head[0] % GRID_WIDTH, new_head[1] % GRID_HEIGHT)

        if new_head in snake or new_head in ROCKS:
            game_over = True

        if not game_over:
            snake.insert(0, new_head)                        # add the new head
            if new_head == food:                             # ate the food
                score = score + POINTS_PER_FOOD
                grow = grow + GROW_PER_FOOD
                food = place_food(snake)
            if grow > 0:
                grow = grow - 1                              # keep the tail: snake grows
            else:
                snake.pop()                                  # remove the tail: same length

        if score > high_score:
            high_score = score

    # --------------------------------------------------------
    # 3. DRAW: paint the new frame
    # --------------------------------------------------------
    draw_game(snake, food, score)
    if score > high_score:
        high_score = score
        draw_text("New High Score: " + str(high_score), 40)
    if game_over:
        draw_text("GAME OVER", HEIGHT // 2 - 40)
        draw_text("Score: " + str(score) + "   R = play again   Q = quit", HEIGHT // 2)
    pygame.display.flip()
    clock.tick(SPEED)

pygame.quit()
