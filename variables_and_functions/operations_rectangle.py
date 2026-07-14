import pygame
import math

# Students Write Here
# --------------------------------------
# two variables determine a rectangle.

# --------------------------------------


pygame.init()

# Window settings
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

# Space reserved for the coordinate scales
LEFT_SCALE_WIDTH = 50
BOTTOM_SCALE_HEIGHT = 50

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("Variables: Rectangle Area and Perimeter")

# Colours
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

font = pygame.font.Font(None, 28)
scale_font = pygame.font.Font(None, 22)

clock = pygame.time.Clock()
running = True


def is_perimeter_correct():
    correct_perimeter = 2 * (rectangle_width + rectangle_height)
    return math.isclose(rectangle_perimeter, correct_perimeter)


def is_area_correct():
    correct_area = rectangle_width * rectangle_height
    return math.isclose(rectangle_area, correct_area)


while running:
    # Check for events.
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Clear the window.
    screen.fill(WHITE)

    # Define the graph area.
    graph_left = LEFT_SCALE_WIDTH
    graph_top = 0
    graph_right = WINDOW_WIDTH
    graph_bottom = WINDOW_HEIGHT - BOTTOM_SCALE_HEIGHT

    graph_width = graph_right - graph_left
    graph_height = graph_bottom - graph_top

    # Draw the left scale line.
    pygame.draw.line(
        screen,
        BLACK,
        (graph_left, graph_top),
        (graph_left, graph_bottom),
        2,
    )

    # Draw the bottom scale line.
    pygame.draw.line(
        screen,
        BLACK,
        (graph_left, graph_bottom),
        (graph_right, graph_bottom),
        2,
    )

    # Draw the horizontal scale.
    for x in range(0, graph_width, 50):
        screen_x = graph_left + x

        pygame.draw.line(
            screen,
            BLACK,
            (screen_x, graph_bottom),
            (screen_x, graph_bottom + 8),
            2,
        )

        label = scale_font.render(str(x), True, BLACK)

        screen.blit(
            label,
            (
                screen_x - label.get_width() // 2,
                graph_bottom + 12,
            ),
        )

    # Draw the vertical scale.
    for y in range(0, graph_height, 50):
        screen_y = graph_bottom - y

        pygame.draw.line(
            screen,
            BLACK,
            (graph_left - 8, screen_y),
            (graph_left, screen_y),
            2,
        )

        label = scale_font.render(str(y), True, BLACK)

        screen.blit(
            label,
            (
                graph_left - label.get_width() - 12,
                screen_y - label.get_height() // 2,
            ),
        )

    # Calculate the top-left position needed to centre the rectangle.
    rectangle_x = graph_left + (graph_width - rectangle_width) // 2
    rectangle_y = graph_top + (graph_height - rectangle_height) // 2

    # Draw the rectangle.
    pygame.draw.rect(
        screen,
        RED,
        (
            rectangle_x,
            rectangle_y,
            rectangle_width,
            rectangle_height,
        ),
    )

    # Display the variable values.
    dimensions_text = font.render(
        (
            f"rectangle_width = {rectangle_width}, "
            f"rectangle_height = {rectangle_height}"
        ),
        True,
        BLACK,
    )

    # Display the student's perimeter calculation.
    perimeter_text = font.render(
        (
            f"Your calculated rectangle's perimeter is "
            f"{rectangle_perimeter} cm"
        ),
        True,
        BLACK,
    )

    perimeter_check = (
        "correct!" if is_perimeter_correct() else "not correct"
    )

    perimeter_check_text = font.render(
        f"It is {perimeter_check}",
        True,
        BLACK,
    )

    # Display the student's area calculation.
    area_text = font.render(
        f"Your calculated rectangle's area is {rectangle_area} cm²",
        True,
        BLACK,
    )

    area_check = "correct!" if is_area_correct() else "not correct"

    area_check_text = font.render(
        f"It is {area_check}",
        True,
        BLACK,
    )

    screen.blit(dimensions_text, (graph_left + 15, 15))
    screen.blit(perimeter_text, (graph_left + 15, 45))
    screen.blit(perimeter_check_text, (graph_left + 15, 75))
    screen.blit(area_text, (graph_left + 15, 105))
    screen.blit(area_check_text, (graph_left + 15, 135))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()