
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
POINTS_PER_FOOD =* 2
GROW_PER_FOOD = 1
WALLS_KILL = True

BACKGROUND_COLOR = (245, 245, 220)
GRID_COLOR = (32, 38, 56)
SNAKE_COLOR = (32, 42, 68)
HEAD_COLOR = (69, 87, 133)
FOOD_COLOR = (235, 80, 80)
TEXT_COLOR = (0, 0, 0)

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

    snake = [
        (start_x - i, start_y)
        for i in range(START_LENGTH)
    ]

    direction = (1, 0)
    food = place_food(snake)

    return snake, direction, food, 0, 0


def place_food(snake):
    empty_spaces = [
        (x, y)
        for x in range(GRID_WIDTH)
        for y in range(GRID_HEIGHT)
        if (x, y) not in snake
    ]

    if not empty_spaces:
        return None

    return random.choice(empty_spaces)


def draw_square(position, color):
    x, y = position

    rect = pygame.Rect(
        x * CELL_SIZE,
        y * CELL_SIZE,
        CELL_SIZE,
        CELL_SIZE
    )

    pygame.draw.rect(screen, color, rect, border_radius=5)


def draw_text(text, y):
    image = font.render(text, True, TEXT_COLOR)

    screen.blit(
        image,
        (WIDTH // 2 - image.get_width() // 2, y)
    )


def draw_game(snake, food, score, high_score):
    screen.fill(BACKGROUND_COLOR)

    # Draw grid
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(
            screen, GRID_COLOR, (x, 0), (x, HEIGHT)
        )

    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(
            screen, GRID_COLOR, (0, y), (WIDTH, y)
        )

    # Draw food
    if food is not None:
        center = (
            food[0] * CELL_SIZE + CELL_SIZE // 2,
            food[1] * CELL_SIZE + CELL_SIZE // 2
        )

        pygame.draw.circle(
            screen, FOOD_COLOR, center, CELL_SIZE // 2
        )

    # Draw snake body
    for part in snake[1:]:
        draw_square(part, SNAKE_COLOR)

    # Draw snake head
    draw_square(snake[0], HEAD_COLOR)

    # Draw scores
    draw_text("Score: " + str(score), 10)
    draw_text("Best: " + str(high_score), 40)


# ============================================================
# PART 4: GAME LOOP
# ============================================================

snake, direction, food, score, grow = new_game()

paused = False
running = True
game_over = False
high_score = 0

while running:

    # --------------------------------------------------------
    # 1. EVENTS
    # --------------------------------------------------------
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:

            if game_over:

                if event.key == pygame.K_r:
                    snake, direction, food, score, grow = new_game()
                    game_over = False

                elif event.key == pygame.K_q:
                    running = False

            elif event.key == pygame.K_UP and direction != (0, 1):
                direction = (0, -1)

            elif event.key == pygame.K_DOWN and direction != (0, -1):
                direction = (0, 1)

            elif event.key == pygame.K_LEFT and direction != (1, 0):
                direction = (-1, 0)

            elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                direction = (1, 0)

    # --------------------------------------------------------
    # 2. UPDATE
    # --------------------------------------------------------
    if not game_over:

        head_x, head_y = snake[0]

        new_head = (
            head_x + direction[0],
            head_y + direction[1]
        )

        # Wall collision
        if WALLS_KILL:
            if (
                new_head[0] < 0
                or new_head[0] >= GRID_WIDTH
                or new_head[1] < 0
                or new_head[1] >= GRID_HEIGHT
            ):
                game_over = True

        else:
            new_head = (
                new_head[0] % GRID_WIDTH,
                new_head[1] % GRID_HEIGHT
            )

        # Check if food will be eaten
        ate_food = new_head == food

        # Check self collision
        # Moving into the current tail position is allowed
        # if the tail will move away this turn.
        body_to_check = snake if ate_food or grow > 0 else snake[:-1]

        if new_head in body_to_check:
            game_over = True

        if not game_over:

            snake.insert(0, new_head)

            if ate_food:
                score += POINTS_PER_FOOD
                grow += GROW_PER_FOOD

                food = place_food(snake)

                if food is None:
                    game_over = True

            if grow > 0:
                grow -= 1
            else:
                snake.pop()

        if score > high_score:
            high_score = score

    # --------------------------------------------------------
    # 3. DRAW
    # --------------------------------------------------------
    draw_game(snake, food, score, high_score)

    if game_over:
        draw_text("GAME OVER", HEIGHT // 2 - 40)
        draw_text(
            "R = Restart   Q = Quit",
            HEIGHT // 2
        )

    pygame.display.flip()
    clock.tick(SPEED)

pygame.quit()
