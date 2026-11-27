import math
import pygame


VERTICES = ((270, 370), (420, 170), (570, 370))
ANGULAR_SPEED = 90 


def rotate(vertices, center, angle):
    cx, cy = center
    c = math.cos(angle)
    s = math.sin(angle)
    rotated_vertices = []

    for x, y in vertices:
        new_x = cx + (x - cx) * c - (y - cy) * s
        new_y = cy + (x - cx) * s + (y - cy) * c
        rotated_vertices.append((new_x, new_y))

    return rotated_vertices


def main():
    pygame.display.init()
    try:
        screen = pygame.display.set_mode((800, 600))
        pygame.display.set_caption("ЛР № 2 | Вращение треугольника | Esc — выход")
        clock = pygame.time.Clock()
        center = (sum(x for x, _ in VERTICES) / 3, sum(y for _, y in VERTICES) / 3)
        angular_speed = math.radians(ANGULAR_SPEED)
        angle = 0

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    return

            screen.fill((235, 235, 235))
            pygame.draw.polygon(screen, (40, 90, 190), rotate(VERTICES, center, angle))
            pygame.display.flip()

            elapsed = clock.tick(60) / 1000
            angle = (angle + angular_speed * elapsed) % math.tau
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
