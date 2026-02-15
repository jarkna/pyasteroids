import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    
    # 1. Create the groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # 2. Assign the groups to the Player class
    Player.containers = (updatable, drawable)

    # 3. Instantiate the player (it now auto-adds to the groups)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    
    dt = 0

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # 4. Update all objects in the updatable group
        updatable.update(dt)

        screen.fill("black")
        
        # 5. Draw all objects in the drawable group
        for obj in drawable:
            obj.draw(screen)
            
        pygame.display.flip()

        # limit the framerate to 60 FPS
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()