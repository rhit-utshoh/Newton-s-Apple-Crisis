import pygame

class Newton:
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.original_image = pygame.image.load("../media/newton.png")
        self.image = pygame.transform.scale(self.original_image, (150, 300))
        self.width = self.image.get_width()
        self.height = self.image.get_height()
        self.x = (screen.get_width() // 2) - (self.width // 2)
        self.y = screen.get_height() - self.height - 10
        self.speed = 5
        self.original_width = 150
        self.original_height = 300

    def become_smaller(self):
        self.image = pygame.transform.scale(self.original_image, (self.original_width, self.original_height))
        self.width = self.original_width
        self.height = self.original_height
        self.y = self.screen.get_height() - self.height - 10

    def move_left(self):
        if self.x > 0:
            self.x -= self.speed

    def move_right(self):
        if self.x < self.screen.get_width() - self.width:
            self.x += self.speed

    def draw(self):
        self.screen.blit(self.image, (self.x, self.y))

    def become_wider(self):
        scale_factor = 1.1
        bottom_center_x = self.x + self.width // 2
        bottom_y = self.y + self.height
        new_width = int(self.width * scale_factor)
        new_height = int(self.height * scale_factor)
        self.image = pygame.transform.scale(self.original_image, (new_width, new_height))
        self.width = new_width
        self.height = new_height
        self.x = bottom_center_x - (self.width // 2)
        self.y = bottom_y - self.height