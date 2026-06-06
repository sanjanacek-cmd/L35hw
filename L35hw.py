import pygame
#import the gaming library pygame

pygame.init()
# initializing all required modules of pygame

screen = pygame.display.set_mode((500, 500))
#set the size-width-and height of the screen

pygame.display.set_caption("shapes in pygame window")
#set the window title

# display loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

    screen.fill((0, 0, 0))

    pygame.draw.rect(screen, "blue", pygame.Rect(0, 0, 80, 80))
    pygame.draw.rect(screen, "white", pygame.Rect(410, 0, 80, 80))
    pygame.draw.rect(screen, "red", pygame.Rect(210, 210, 80, 80))

    # EASY TEXT PART
    font = pygame.font.Font(None, 30)
    text = font.render("Shapes In Pygame", True, (255, 255))
    screen.blit(text, (200, 10))

    pygame.display.update()














































