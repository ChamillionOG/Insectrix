import random
import pygame

class WindSpinner:
    def __init__(self, screen_width, screen_height, load_scaled, sx):
        self.width = screen_width
        self.height = screen_height
        self.sx = sx

        self.fans_image = load_scaled("assets/images/spinner_fan.png", 128, 128)
        self.rotation = random.randint(0, 360)

        self.spinner_count = 4
        self.rotation_speed = random.randint(120, 180)
        self.spinner_positions = []

        self.create_spinners()

    def create_spinners(self):
        spacing = self.sx(115)

        for i in range(self.spinner_count):
            x = (self.width / 1.5) + (spacing * (i + 1))
            y = (self.height - self.sx(175)) - self.sx(random.uniform(-50, 75))

            self.spinner_positions.append((x, y))

    def update(self, dt):
        self.rotation = (self.rotation + self.rotation_speed * dt) % 360

    def draw(self, screen):
        for x, y in self.spinner_positions:
            rotated = pygame.transform.rotate(self.fans_image, self.rotation)

            stand_width = self.sx(6)
            stand_height = self.sx(500)
            
            pygame.draw.rect(screen, (0, 0, 0), (x - stand_width // 2, y, stand_width, stand_height))

            rect = rotated.get_rect(center=(x, y))
            screen.blit(rotated, rect)