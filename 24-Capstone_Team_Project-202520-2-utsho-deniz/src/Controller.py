"""
The  Controller  file for the Model-View-Controller architecture for our game.
Its   get_and_handle_events   method is called repeatedly by the main game loop.
At each call, it gets and handles whatever event(s) occurred,
typically by asking the various objects of the Game to do things.

Team members: Utsho, Deniz
"""
# Done: Put the names of your entire team in the above doc-string.

"""
Academic Integrity: I got help on this module from:
         PUT_HERE_THE_NAMES_OF_PEOPLE_WHO_HELPED_YOU_ON_THIS_MODULE_(IF_ANY).
"""  # Done: If you got help from anyone on this module, list their names here.

import pygame

class Controller:
    def __init__(self, game):
        self.game = game

    def exit_if_time_to_quit(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

    def get_and_handle_events(self):
        events = pygame.event.get()
        self.exit_if_time_to_quit(events)
        if self.game.game_state == "quiz":
            for event in events:
                self.game.handle_event(event)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.game.newton.move_left()
        if keys[pygame.K_RIGHT]:
            self.game.newton.move_right()