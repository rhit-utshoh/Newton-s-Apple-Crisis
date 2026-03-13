import pygame
from Apple import Apple
import random
from Leibniz import Leibniz

class AppleSpawner:
    def __init__(self, screen: pygame.Surface):
        self.screen = screen
        self.apples = []
        self.leibniz_objects = []
        self.spawn_rate = 650
        self.leibniz_spawn_rate = 900
        self.cycle_count = 0
        self.score_count = 0

    def spawn_apple(self):
        if random.randint(1, self.spawn_rate) == 1:
            self.apples.append(Apple(self.screen))
        # Leibniz
        if random.randint(1, self.leibniz_spawn_rate) == 1:
            self.leibniz_objects.append(Leibniz(self.screen))

    def draw(self):
        for apple in self.apples:
            apple.draw()
        for leibniz in self.leibniz_objects:
            leibniz.draw()

    def update(self):
        self.cycle_count += 1
        for apple in self.apples[:]:
            apple.update()
            if apple.y > self.screen.get_height():
                self.apples.remove(apple)
                self.score_count += 1
        for leibniz in self.leibniz_objects[:]:
            leibniz.update()
            if leibniz.y > self.screen.get_height():
                self.leibniz_objects.remove(leibniz)
        if self.cycle_count % 10 == 0 and self.apples:
            for apple in self.apples:
                apple.fall_speed += 0.1
        if self.cycle_count % 10 == 0 and self.leibniz_objects:
            for leibniz in self.leibniz_objects:
                leibniz.fall_speed += 0.1

    def increase_spawn_rate(self):
        if self.spawn_rate > 30:
            self.spawn_rate -= 15
        if self.leibniz_spawn_rate > 300:
            self.leibniz_spawn_rate -= 50

