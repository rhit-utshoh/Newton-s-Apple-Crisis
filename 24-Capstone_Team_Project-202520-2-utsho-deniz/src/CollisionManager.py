

import pygame
from Apple import Apple
from Newton import Newton
import pygame


class CollisionManager:
    def __init__(self, apple_spawner):
        self.apple_spawner = apple_spawner

    def check_collisions(self, newton: 'Newton', apples: list, leibniz_objects: list):
        head_height = newton.height // 4
        newton_head_rect = pygame.Rect(newton.x + 50, newton.y, newton.width - 100, head_height)


        for apple in apples[:]:
            apple_rect = pygame.Rect(apple.x, apple.y, apple.width, apple.height)
            if newton_head_rect.colliderect(apple_rect):
                apples.remove(apple)
                return "apple_hit"

        #Leibniz
        for leibniz in leibniz_objects[:]:
            leibniz_rect = pygame.Rect(leibniz.x, leibniz.y, leibniz.width, leibniz.height)
            if newton_head_rect.colliderect(leibniz_rect):
                leibniz_objects.remove(leibniz)
                newton.become_smaller()
                self.apple_spawner.score_count += 10
                return "leibniz_collected"
        return False