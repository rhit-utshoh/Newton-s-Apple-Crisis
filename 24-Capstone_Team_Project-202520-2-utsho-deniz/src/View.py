"""
The  View  file for the Model-View-Controller architecture for our game.
Its   draw_everything   method is called repeatedly by the main game loop.
At each call, it displays a view of the game,
typically by asking the various objects of the Game to draw themselves.

Team members: Utsho, Deniz
"""
# Done: Put the names of your entire team in the above doc-string.

"""
Academic Integrity: I got help on this module from:
         PUT_HERE_THE_NAMES_OF_PEOPLE_WHO_HELPED_YOU_ON_THIS_MODULE_(IF_ANY).
"""  # Done: If you got help from anyone on this module, list their names here.

import pygame



class View:
    def __init__(self, screen, game):
        self.screen = screen
        self.game = game
        self.background = pygame.image.load("../media/background.png")

    def draw_everything(self):
        self.screen.blit(self.background, (0, 0))

        self.game.draw_game()

        font = pygame.font.Font(None, 36)
        score_text = font.render(f'Score: {self.game.apple_spawner.score_count}', True, (255, 0, 0))
        elapsed = self.game.get_elapsed_time()
        time_text = font.render(f"Time: {elapsed}s", True, (255, 0, 0))
        self.screen.blit(time_text, (10, 40))
        self.screen.blit(score_text, (10, 10))
        pygame.display.flip()

        if self.game.game_state == "game_over":
            game_over_text = font.render("Game Over! Press R to Restart or Q to Quit", True, (255, 255, 255))
            self.screen.blit(game_over_text, (self.screen.get_width() // 2 - 200, self.screen.get_height() // 2))

        pygame.display.flip()