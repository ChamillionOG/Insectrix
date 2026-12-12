import pygame

class AnimatedCharacter:
    def __init__(self, char, x, y, font, color, sx, delay_frames=0):
        self.char = char
        self.x = x
        self.target_y = y
        self.start_y = y + sx(8)

        self.y = self.start_y
        self.progress = 0.0
        self.speed = 0.2
        self.delay_frames = delay_frames

        self.surface = font.render(char, True, color)

    def ease_out_back(self, t):
        c1 = 1.70158
        c3 = c1 + 1
        return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

    def update(self):
        if self.delay_frames > 0:
            self.delay_frames -= 1
            return

        self.progress = min(1.0, self.progress + self.speed)
        eased = self.ease_out_back(self.progress)

        self.y = self.start_y + (self.target_y - self.start_y) * eased

    def draw(self, screen):
        if self.delay_frames > 0:
            return
        screen.blit(self.surface, (self.x, self.y))

class DescriptionBox:
    def __init__(self, text, pos, font, max_width, sx):
        self.text = text
        self.x, self.y = pos
        self.font = font
        self.max_width = max_width

        self.text_color = (255, 255, 255)
        self.bg_color = (30, 30, 30)
        self.border_color = (255, 255, 255)
        self.stagger_time = 50

        self.characters = []
        self.padding = sx(20)

        self.create_characters(sx)

    def wrap_text(self):
        words = self.text.split(" ")
        lines = []
        current_line = ""

        for word in words:
            test_line = current_line + word + " "

            if self.font.size(test_line)[0] <= self.max_width:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = word + " "

        lines.append(current_line)

        return lines

    def create_characters(self, sx):
        lines = self.wrap_text()
        total_chars = sum(len(line) for line in lines if line)

        y_offset = 0
        char_index = 0
        delay_step = self.stagger_time / max(1, total_chars)

        for line in lines:
            x_offset = 0

            for char in line:
                self.characters.append(AnimatedCharacter(
                    char,
                    self.x + self.padding + x_offset,
                    self.y + self.padding + y_offset,
                    self.font,
                    self.text_color,
                    sx,
                    delay_frames=char_index * delay_step
                ))

                x_offset += self.font.size(char)[0]
                char_index += 1

            y_offset += self.font.get_height()

        width = self.max_width + self.padding * 3
        height = y_offset + self.padding * 3
        self.rect = pygame.Rect(self.x, self.y, width, height)

    def update(self):
        for character in self.characters:
            character.update()

    def draw(self, screen):
        pygame.draw.rect(screen, self.bg_color, self.rect, border_radius=8)
        pygame.draw.rect(screen, self.border_color, self.rect, 2, border_radius=8)

        for character in self.characters:
            character.draw(screen)