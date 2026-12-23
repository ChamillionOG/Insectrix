import pygame

class Transition:
    def __init__(self, screen_width, screen_height, Scale):
        self.screen_width = screen_width
        self.screen_height = screen_height

        self.Scale = Scale

        self.active = False
        self.state = "inactive"

        self.rect = pygame.Rect(0, -screen_height, screen_width, screen_height)

        self.transition_speed = 0
        self.color = (0, 0, 0)

    def trigger(self, transition_speed=0.04, color=(0, 0, 0)):
        if self.active:
            print("Transition is currently active.")
            return

        self.active = True
        self.state = "entering"
        self.rect.y = -self.screen_height

        self.transition_speed = transition_speed
        self.color = color

    def draw(self, screen):
        if not self.active:
            return
        
        if self.state == "entering":
            self.rect.y += (0, self.rect.y) * self.transition_speed

            if abs(self.rect.y) < self.Scale(2):
                self.rect.y = 0
                self.state = "exiting"

        elif self.state == "exiting":
            target = self.screen_height + self.Scale(50)

            self.rect.y += (target - self.rect.y) * self.transition_speed

            if self.rect.y >= self.screen_height:
                self.active = False
                self.state = "inactive"

        pygame.draw.rect(screen, self.color, self.rect)