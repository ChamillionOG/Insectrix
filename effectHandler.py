#!!!! Add UI Part

class Effect:
    def __init__(self, name, config, load_scaled):
        self.name = name
        self.type = config["type"] # "static" or "stacking"
        self.stat = config["stat"]
        self.mode = config["mode"] # "multi" or "add"
        self.value = config["value"]
        self.max_stacks = config["max_stacks"]
        self.duration = config["duration"] * 1000
        self.image = load_scaled(config["image"], 58, 58)
        self.description = config["description"]
        
        self.timer = 0
        self.stacks = 0
        self.stat_change = 0

        self.rect = None

    @property
    def is_active(self):
        return self.stacks > 0

    @property
    def remaining_time(self):
        return self.timer / 1000

    def _apply(self, data):
        base = data[self.stat] - self.stat_change

        if self.mode == "multi":
            change = base * (self.value - 1)
        else:
            change = self.value

        if isinstance(data[self.stat], int) and float(self.value).is_integer():
            change = round(change)
        else:
            change = round(change, 2)

        data[self.stat] = round(data[self.stat] + change, 2)
        self.stat_change = round(self.stat_change + change, 2)

    def _revert(self, data):
        data[self.stat] = round(data[self.stat] - self.stat_change, 2)
        self.stat_change = 0
        self.stacks = 0
        self.timer = 0

    def trigger(self, data):
        if self.type == "stacking":
            if self.stacks < self.max_stacks:
                self.stacks += 1
                self._apply(data)
        elif not self.is_active:
            self.stacks = 1
            self._apply(data)

        self.timer = self.duration

    def update(self, dt, data):
        if not self.is_active: return

        self.timer -= dt
        if self.timer <= 0:
            self._revert(data)

    def clear(self, data):
       if self.is_active:
           self._revert(data)

    def reset(self):
        self.stat_change = 0
        self.stacks = 0
        self.timer = 0

class EffectManager:
    def __init__(self, effects_list, load_scaled, font, sx, sy, screen_width):
        self.effects = {name: Effect(name, config, load_scaled) for name, config in effects_list.items()}

        self.sx = sx
        self.sy = sy
        self.screen_width = screen_width

        self.frame = load_scaled("assets/ui/square_frame.png", 74, 74)
        self.timer_font = font("ThinBold", 18)
        self.stack_font = font("ThinBold", 22)

        self.spacing = sx(90)
        self.y = sy(150)

    def trigger(self, name, data):
        self.effects[name].trigger(data)

    def update(self, dt, data):
        for effect in self.effects.values():
            effect.update(dt, data)

    def is_active(self, name):
        return self.effects[name].is_active

    def stacks(self, name):
        return self.effects[name].stacks

    def remaining_time(self, name):
        return self.effects[name].remaining_time

    def clear(self, name, data):
        return self.effects[name].clear(data)

    def print(self):
        for effect in self.effects.values():
            print(effect)

    def clear_all(self, data):
        for effect in self.effects.values():
            effect.clear(data)

    def reset_all(self):
        for effect in self.effects.values():
            effect.reset()

    def save_copy(self, data):
        copy = dict(data)

        for effect in self.effects.values():
            if effect.is_active:
                copy[effect.stat] -= effect.stat_change

        return copy

    def get_hovered(self, mouse_pos):
        for effect in self.effects.values():
            if effect.is_active and effect.rect and effect.rect.collidepoint(mouse_pos):
                return effect
        
        return None

    def is_hovering(self, mouse_pos):
        return self.get_hovered(mouse_pos) is not None

    def format_time(self, seconds):
        seconds = int(seconds)
        if seconds >= 60:
            return f"{seconds // 60}:{seconds % 60:02d}"
        return f"{seconds}s"

    def draw(self, screen):
        active = [effect for effect in self.effects.values() if effect.is_active]
        if not active: return

        start_x = self.screen_width / 2 - (len(active) -1) * self.spacing / 2

        for i, effect in enumerate(active):
            center = (start_x + i * self.spacing, self.y)

            frame_rect = self.frame.get_rect(center=center)
            effect.rect = frame_rect
            screen.blit(self.frame, frame_rect)
            screen.blit(effect.image, effect.image.get_rect(center=center))

            timer_text = self.timer_font.render(self.format_time(effect.remaining_time), True, (255, 255, 255))
            screen.blit(timer_text, timer_text.get_rect(center=(center[0], center[1] + self.sy(50))))

            if effect.type == "stacking" and effect.stacks > 1:
                stack_text = self.stack_font.render(f"x{effect.stacks}", True, (255, 255, 255))
                shadow_text = self.stack_font.render(f"x{effect.stacks}", True, (0, 0, 0))

                pos = stack_text.get_rect(bottomright=(frame_rect.right - self.sx(4), frame_rect.bottom - self.sy(4)))

                screen.blit(shadow_text, (pos.x + self.sx(2), pos.y + self.sy(2)))
                screen.blit(stack_text, pos)