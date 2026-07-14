import pygame


# Students Write Here 
# --------------------------------------

# --------------------------------------
pygame.init()

# Window size
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

# Space for the scales
LEFT_BORDER = 60
BOTTOM_BORDER = 60

# Square settings
SQUARE_SIZE = 50

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Variables and Coordinates")

clock = pygame.time.Clock()
font = pygame.font.Font(None, 24)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (square_red_level, 0, 0)
LIGHT_GREY = (220, 220, 220)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(WHITE)

    # The bottom-left corner of the graph
    graph_left = LEFT_BORDER
    graph_bottom = WINDOW_HEIGHT - BOTTOM_BORDER

    # Draw light grid lines
    for x in range(0, WINDOW_WIDTH - LEFT_BORDER, 50):
        screen_x = graph_left + x

        pygame.draw.line(
            screen,
            LIGHT_GREY,
            (screen_x, 0),
            (screen_x, graph_bottom),
            1,
        )

    for y in range(0, graph_bottom, 50):
        screen_y = graph_bottom - y

        pygame.draw.line(
            screen,
            LIGHT_GREY,
            (graph_left, screen_y),
            (WINDOW_WIDTH, screen_y),
            1,
        )

    # Draw the left scale line
    pygame.draw.line(
        screen,
        BLACK,
        (graph_left, 0),
        (graph_left, graph_bottom),
        3,
    )

    # Draw the bottom scale line
    pygame.draw.line(
        screen,
        BLACK,
        (graph_left, graph_bottom),
        (WINDOW_WIDTH, graph_bottom),
        3,
    )

    # Draw numbers and marks on the bottom scale
    for x in range(0, WINDOW_WIDTH - LEFT_BORDER, 50):
        screen_x = graph_left + x

        pygame.draw.line(
            screen,
            BLACK,
            (screen_x, graph_bottom),
            (screen_x, graph_bottom + 10),
            2,
        )

        number = font.render(str(x), True, BLACK)

        screen.blit(
            number,
            (
                screen_x - number.get_width() // 2,
                graph_bottom + 15,
            ),
        )

    # Draw numbers and marks on the left scale
    for y in range(0, graph_bottom, 50):
        screen_y = graph_bottom - y

        pygame.draw.line(
            screen,
            BLACK,
            (graph_left - 10, screen_y),
            (graph_left, screen_y),
            2,
        )

        number = font.render(str(y), True, BLACK)

        screen.blit(
            number,
            (
                graph_left - number.get_width() - 15,
                screen_y - number.get_height() // 2,
            ),
        )

    # Convert graph coordinates into Pygame screen coordinates
    square_screen_x = graph_left + square_h
    square_screen_y = graph_bottom - square_v - SQUARE_SIZE

    # Draw the red square
    pygame.draw.rect(
        screen,
        RED,
        (
            square_screen_x,
            square_screen_y,
            SQUARE_SIZE,
            SQUARE_SIZE,
        ),
    )

    # Display the variable values
    variable_text = font.render(
        f"square_h = {square_h}    square_v = {square_v}",
        True,
        BLACK,
    )

    screen.blit(variable_text, (graph_left + 15, 15))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()