import pygame
import math

# Students Write Here
# --------------------------------------
# Three variables determin a right trapzoid -- trapezoid_bottom, trapezoid_top and trapezoid_height


# --------------------------------------


pygame.init()

# Window settings
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600

# Space reserved for the coordinate scales
LEFT_SCALE_WIDTH = 50
BOTTOM_SCALE_HEIGHT = 50

screen = pygame.display.set_mode(
    (WINDOW_WIDTH, WINDOW_HEIGHT)
)

pygame.display.set_caption(
    "Variables: Right Trapezoid Area and Perimeter"
)

# Colours
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

font = pygame.font.Font(None, 28)
scale_font = pygame.font.Font(None, 22)

clock = pygame.time.Clock()
running = True


def is_perimeter_correct():
    correct_horizontal_difference = abs(
        trapezoid_bottom - trapezoid_top
    )

    correct_slanted_side = math.sqrt(
        correct_horizontal_difference ** 2
        + trapezoid_height ** 2
    )

    correct_perimeter = (
        trapezoid_bottom
        + trapezoid_top
        + trapezoid_height
        + correct_slanted_side
    )

    return math.isclose(
        trapezoid_perimeter,
        correct_perimeter,
    )


def is_area_correct():
    correct_area = (
        trapezoid_bottom + trapezoid_top
    ) * trapezoid_height / 2

    return math.isclose(
        trapezoid_area,
        correct_area,
    )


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
    graph_bottom = (
        WINDOW_HEIGHT - BOTTOM_SCALE_HEIGHT
    )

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

        label = scale_font.render(
            str(x),
            True,
            BLACK,
        )

        screen.blit(
            label,
            (
                screen_x
                - label.get_width() // 2,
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

        label = scale_font.render(
            str(y),
            True,
            BLACK,
        )

        screen.blit(
            label,
            (
                graph_left
                - label.get_width()
                - 12,
                screen_y
                - label.get_height() // 2,
            ),
        )

    # Find the position needed to centre the trapezoid.
    trapezoid_left = (
        graph_left
        + (graph_width - trapezoid_bottom) // 2
    )

    trapezoid_bottom_y = (
        graph_top
        + (graph_height + trapezoid_height) // 2
    )

    trapezoid_top_y = (
        trapezoid_bottom_y - trapezoid_height
    )

    # Calculate the four corners.
    bottom_left = (
        trapezoid_left,
        trapezoid_bottom_y,
    )

    bottom_right = (
        trapezoid_left + trapezoid_bottom,
        trapezoid_bottom_y,
    )

    top_left = (
        trapezoid_left,
        trapezoid_top_y,
    )

    top_right = (
        trapezoid_left + trapezoid_top,
        trapezoid_top_y,
    )

    # Draw the right trapezoid.
    pygame.draw.polygon(
        screen,
        RED,
        [
            bottom_left,
            bottom_right,
            top_right,
            top_left,
        ],
    )

    # Draw a small right-angle marker.
    marker_size = 20

    pygame.draw.line(
        screen,
        BLACK,
        (
            trapezoid_left,
            trapezoid_bottom_y - marker_size,
        ),
        (
            trapezoid_left + marker_size,
            trapezoid_bottom_y - marker_size,
        ),
        2,
    )

    pygame.draw.line(
        screen,
        BLACK,
        (
            trapezoid_left + marker_size,
            trapezoid_bottom_y - marker_size,
        ),
        (
            trapezoid_left + marker_size,
            trapezoid_bottom_y,
        ),
        2,
    )

    # Display the variable values.
    dimensions_text = font.render(
        (
            f"bottom = {trapezoid_bottom}, "
            f"top = {trapezoid_top}, "
            f"height = {trapezoid_height}"
        ),
        True,
        BLACK,
    )

    slanted_side_text = font.render(
        (
            "Calculated slanted side = "
            f"{trapezoid_slanted_side:.2f} cm"
        ),
        True,
        BLACK,
    )

    perimeter_text = font.render(
        (
            "Your calculated trapezoid's perimeter is "
            f"{trapezoid_perimeter:.2f} cm"
        ),
        True,
        BLACK,
    )

    perimeter_check = (
        "correct!"
        if is_perimeter_correct()
        else "not correct"
    )

    perimeter_check_text = font.render(
        f"It is {perimeter_check}",
        True,
        BLACK,
    )

    area_text = font.render(
        (
            "Your calculated trapezoid's area is "
            f"{trapezoid_area:.2f} cm²"
        ),
        True,
        BLACK,
    )

    area_check = (
        "correct!"
        if is_area_correct()
        else "not correct"
    )

    area_check_text = font.render(
        f"It is {area_check}",
        True,
        BLACK,
    )

    screen.blit(
        dimensions_text,
        (graph_left + 15, 15),
    )

    screen.blit(
        slanted_side_text,
        (graph_left + 15, 45),
    )

    screen.blit(
        perimeter_text,
        (graph_left + 15, 75),
    )

    screen.blit(
        perimeter_check_text,
        (graph_left + 15, 105),
    )

    screen.blit(
        area_text,
        (graph_left + 15, 135),
    )

    screen.blit(
        area_check_text,
        (graph_left + 15, 165),
    )

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
