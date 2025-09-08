import characters
import constas

class Characters:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.size = 20
        self.inventory = ["wodden sword", "shield", "health potion"]
        
    def draw(self, screen):
        pygame.draw.rect(screen, constas.GREEN, (self.x, self.y, self.size, self.size))

    def move(self, dx, dy):
        self.x += dx
        self.y += dy