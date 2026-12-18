
import pygame
import time


class StatisticsOverlay:
    def __init__(self, x=20, y=20):
        self.rect = pygame.Rect(x, y, 250, 115)

        # Dragging
        self.dragging = False
        self.drag_offset = (0, 0)

        # Earnings tracking
        self.total_earned = 0
        self.session_start = time.time()

        # Fonts
        self.font = pygame.font.SysFont("Arial", 16, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 15)

        # Colors
        self.background = (30, 35, 32)
        self.header = (45, 55, 47)
        self.text_color = (235, 235, 235)
        self.accent = (145, 210, 125)

    # Track earnings
    def add_earnings(self, amount):
        self.total_earned += amount

    # Calculate average earnings per minute
    def get_per_minute(self):
        elapsed = (time.time() - self.session_start) / 60

        if elapsed <= 0:
            return 0

        return self.total_earned / elapsed

    # Handle dragging
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            header = pygame.Rect(
                self.rect.x,
                self.rect.y,
                self.rect.width,
                28
            )

            if header.collidepoint(event.pos):
                self.dragging = True
                self.drag_offset = (
                    self.rect.x - event.pos[0],
                    self.rect.y - event.pos[1]
                )

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.dragging = False

        elif event.type == pygame.MOUSEMOTION:
            if self.dragging:
                self.rect.x = event.pos[0] + self.drag_offset[0]
                self.rect.y = event.pos[1] + self.drag_offset[1]

    # Draw overlay
    def draw(self, screen):
        pygame.draw.rect(
            screen, self.background, self.rect,
            border_radius=8
        )

        header = pygame.Rect(
            self.rect.x, self.rect.y,
            self.rect.width, 28
        )

        pygame.draw.rect(
            screen, self.header, header,
            border_top_left_radius=8,
            border_top_right_radius=8
        )

        pygame.draw.rect(
            screen, (80, 90, 80), self.rect,
            width=1, border_radius=8
        )

        title = self.font.render(
            "INSECTRIX STATISTICS",
            True, self.text_color
        )

        screen.blit(title, (self.rect.x + 10, self.rect.y + 6))

        earnings_label = self.small_font.render(
            "SESSION EARNINGS",
            True, (165, 175, 165)
        )

        screen.blit(
            earnings_label,
            (self.rect.x + 10, self.rect.y + 38)
        )

        total = self.font.render(
            f"{self.total_earned:,.0f}",
            True, self.accent
        )

        screen.blit(total, (self.rect.x + 10, self.rect.y + 54))

        per_minute = self.small_font.render(
            f"+{self.get_per_minute():,.0f} / min",
            True, self.text_color
        )

        screen.blit(
            per_minute,
            (self.rect.x + 10, self.rect.y + 84)
        )
