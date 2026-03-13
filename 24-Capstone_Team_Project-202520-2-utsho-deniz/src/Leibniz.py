import pygame
import random

class Leibniz:
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.image = pygame.image.load("../media/leibniz.png")
        self.image = pygame.transform.scale(self.image, (40, 40))
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.x = random.randint(0, screen.get_width() - self.width)
        self.y = 0
        self.fall_speed = 3

    def fall(self):
        self.y += self.fall_speed

    def draw(self):
        self.screen.blit(self.image, (self.x, self.y))

    def update(self):
        self.fall()