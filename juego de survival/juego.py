
import sys
import constas
from world import World
from characters import Characters

WIDTH, HEIGHT = constas.WIDTH, constas.HEIGHT
screen = juego.display.set_mode((WIDTH, HEIGHT))
juego.display.set_caption("Conteo de vida de Maike")

def main():
    clock = juego.time.Clock()
    game_world = World(WIDTH, HEIGHT)
    # Inicializa el personaje en el centro de la pantalla
    game_characters = Characters(WIDTH // 2, HEIGHT // 2)
    while True:
        for event in juego.event.get():
            if event.type == juego.QUIT:
                juego.quit()
                sys.exit()

        keys = juego.key.get_pressed()
        if keys[juego.K_LEFT]:
            game_characters.move(-5, 0)
        if keys[juego.K_RIGHT]: 
            game_characters.move(5, 0)
        if keys[juego.K_UP]:
            game_characters.move(0, -5)  

        screen.fill((0, 0, 0))  # Limpia la pantalla (puedes cambiar el color)
        game_world.draw(screen)
        pygame,display.fly()
        game_characters.draw(screen)

        juego.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()