
import pygame
import random

class Apple:
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.original_image = pygame.image.load("../media/apple.png")
        self.image = pygame.transform.scale(self.original_image, (40, 40))
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.x = random.randint(0, screen.get_width() - self.width)
        self.y = 0
        self.fall_speed = 5
        self.angle = 0
        self.rotate_speed = 3

    def rotate(self):
        self.angle += self.rotate_speed
        rotated_img= pygame.transform.rotate(self.original_image, self.angle)
        old_center = (self.x + self.width // 2, self.y + self.height // 2)
        self.image = rotated_img
        self.width, self.height = self.image.get_size()
        new_rect = self.image.get_rect(center=old_center)
        self.x = new_rect.x
        self.y = new_rect.y

    def fall(self):
        self.y += self.fall_speed

    def update(self):
        self.rotate()
        self.fall()

    def draw(self):
        self.screen.blit(self.image, (self.x, self.y))
