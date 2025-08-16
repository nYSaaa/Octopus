import pygame

pygame.init()
pygame.display.set_caption("Octopus")
screen_width = 612
screen_height = 344
screen = pygame.display.set_mode([screen_width,screen_height])

class Octopus(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("octopus.png").convert_alpha()
        self.rect = self.image.get_rect()
    
    def update(self ,keys):
        if keys[pygame.K_UP]:
            self.rect.move_ip(0,-5)
        if keys[pygame.K_DOWN]:
            self.rect.move_ip(0,5)
        if keys[pygame.K_LEFT]:
            self.rect.move_ip(-5,0)
        if keys[pygame.K_RIGHT]:
            self.rect.move_ip(5,0)
    
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > screen_width:
            self.rect.right = screen_width
        if self.rect.top <= 0:
            self.rect.top = 0
        if self.rect.bottom >= screen_height:
            self.rect.bottom = screen_height

sprites = pygame.sprite.Group()

def start():
    octopus = Octopus()
    sprites.add(octopus)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit(0)
        
        keys = pygame.key.get_pressed()
        octopus.update(keys)

        screen.blit(pygame.image.load("underwater.jpg"), (0,0))
        sprites.draw(screen)

start()
