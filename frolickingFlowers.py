import pygame
import random

class Petal:
    def __init__(self, screen_width, screen_height, scale, image):
        self.base_image = image
        self.image = image
        self.screen_width = screen_width

        self.x = 0.0
        self.y = random.uniform(0, screen_height / 2)

        self.speed_x = random.uniform(300, 375) * scale
        self.speed_y = 100 * scale
        self.rotation_speed = random.uniform(120, 160)
        self.angle = random.uniform(0, 360)

        self.rect = self.image.get_rect(center=(self.x, self.y))

    @property
    def dead(self):
        return self.rect.left > self.screen_width

    def update(self, dt):
        self.x += self.speed_x * dt
        self.y += self.speed_y * 1.5 * dt
        self.angle += self.rotation_speed * dt

        self.image = pygame.transform.rotate(self.base_image, -self.angle)
        self.rect = self.image.get_rect(center=(self.x, self.y))

    def clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)

    def draw(self, screen):
        screen.blit(self.image, self.rect)