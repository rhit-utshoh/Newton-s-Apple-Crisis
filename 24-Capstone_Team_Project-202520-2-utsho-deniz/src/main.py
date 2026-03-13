"""
The  main  file for the Model-View-Controller (MVC) architecture for our game.
It:
   1. Initializes pygame, the screen and a Clock (for the frame rate).
   2. Constructs a Game (model), View and Controller.
   3. Runs the game loop, which repeatedly (per the frame rate):
      -- Asks the Controller object to get and respond to events.
      -- Asks the Game object to run one cycle.
      -- Asks the View object to draw everything.

Team members: Utsho, Deniz
"""
# Done: Put the names of your entire team in the above doc-string.

"""
Academic Integrity: I got help on this module from:
         PUT_HERE_THE_NAMES_OF_PEOPLE_WHO_HELPED_YOU_ON_THIS_MODULE_(IF_ANY).
"""  # Done: If you got help from anyone on this module, list their names here.

import pygame
from Game import Game
from Controller import Controller
from View import View

def main():
    pygame.init()
    pygame.mixer.init()
    screen = pygame.display.set_mode((1065, 768))
    pygame.display.set_caption("Newton's Apple Crisis")

    game = Game(screen)
    view = View(screen, game)
    controller = Controller(game)

    clock = pygame.time.Clock()


    pygame.mixer.music.load("../media/no_surprises.mp3")
    pygame.mixer.music.set_volume(0.5)
    pygame.mixer.music.play(-1)

    running = True
    while running:
        if game.game_state == "start_screen":
            game.show_start_screen()

        elif game.game_state == "running":
            clock.tick(60)
            controller.get_and_handle_events()
            game.run_one_cycle()
            view.draw_everything()

        elif game.game_state == "quiz":
            clock.tick(60)
            controller.get_and_handle_events()
            game.run_one_cycle()
            view.draw_everything()

        elif game.game_state == "game_over":
            game.show_game_over_screen()
            pygame.mixer.music.stop()

        pygame.display.flip()

main()



