import pygame

class App:
    def __init__(self, name, padding, load_scaled, Scale):
        self.name = name
        self.padding = padding

        self.icon = load_scaled(f"assets/phone/{name}.png", 64)
        self.rect = self.icon.get_rect()

        self.is_open = False
        self.is_hovering = False

        self.load_scaled = load_scaled
        self.Scale = Scale

    def open(self):
        self.is_open = True

    def close(self):
        self.is_open = False

    def handle_event(self, event):
        pass

    def update(self, dt):
        pass

    def draw(self, screen):
        pass

    def draw_icon(self, screen, phone_rect):
        self.rect.topleft = (phone_rect.x + self.padding[0], phone_rect.y + self.padding[1])
        self.is_hovering = self.rect.collidepoint(pygame.mouse.get_pos())
        screen.blit(self.icon, self.rect)


class PhoneManager:
    def __init__(self, load_scaled, Scale):
        self.phone_off = load_scaled("assets/phone/phone_off.png", 200)
        self.phone_on = load_scaled("assets/phone/phone_on.png", 200)

        self.phone_status = False
        self.image = self.phone_off
        self.rect = self.image.get_rect()

        self.target_y = self.rect.y

        self.apps = [SellApp(load_scaled, Scale)]
        self.active_app = None

        self.Scale = Scale

    def open_phone(self):
        self.phone_status = True
        self.image = self.phone_on

    def close_phone(self):
        if self.active_app:
            self.close_app()

        self.phone_status = False
        self.image = self.phone_off

    def open_app(self, app):
        if self.active_app:
            self.close_app()

        self.active_app = app
        app.open()

    def close_app(self):
        if self.active_app:
            self.active_app.close()
            self.active_app = None

    def handle_event(self, event):
        if not self.phone_status:
            return

        if self.active_app:
            self.active_app.handle_event(event)

    def update(self, dt, screen, screen_height, data, container_manager, container_bugs, bugs_list, popups, font, Bug, PopupText):
        speed = self.Scale(20)

        if self.rect.bottom < self.target_y:
            self.rect.bottom += speed
            if self.rect.bottom > self.target_y:
                self.rect.bottom = self.target_y
        elif self.rect.bottom > self.target_y:
            self.rect.bottom -= speed
            if self.rect.bottom < self.target_y:
                self.rect.bottom = self.target_y

        if self.active_app:
            self.active_app.update(dt, screen, screen_height, data, container_manager, container_bugs, bugs_list, popups, font, Bug, PopupText)

            if isinstance(self.active_app, SellApp):
                if self.active_app.selling:
                    self.image = self.active_app.get_phone_image()
                else:
                    self.image = self.phone_on

    def draw(self, screen):
        screen.blit(self.image, self.rect)

        if self.phone_status:
            for app in self.apps:
                app.draw_icon(screen, self.rect)

            if self.active_app:
                self.active_app.draw(screen)

class SellApp(App):
    def __init__(self, load_scaled, Scale):
        super().__init__("sell_app", (20, 30), load_scaled, Scale)

        self.sell_frame_one = load_scaled("assets/phone/phone_sell1.png", 300, 518.4)
        self.sell_frame_two = load_scaled("assets/phone/phone_sell2.png", 300, 518.4)

        self.selling = False
        self.sell_timer = 0
        self.sell_duration = 0
        self.sell_frame = 0

    def start(self, sellplans_list, data):
        if data["bugs"] <= 0:
            return

        plan_type = data["sell_plan"]

        self.selling = True
        self.sell_timer = 0
        self.sell_frame = 0
        self.sell_duration = sellplans_list[plan_type]["cooldown"]

    def update(self, dt, screen, screen_height, data, container_manager, container_bugs, bugs_list, popups, font, Bug, PopupText):
        if not self.selling:
            return

        self.sell_timer += dt
        self.sell_duration -= dt

        if self.sell_timer >= 0.5:
            self.sell_timer = 0
            self.sell_frame = 1 - self.sell_frame

        if self.sell_duration <= 0:
            total = 0

            for bug_name, amount in data["container"]["bugs"].items():
                bug_value = bugs_list[bug_name]["value"]
                total += round((bug_value + data["insectra_per_bug"]) * amount * data["environment_multiplier"] * data["effect_multiplier"])

            data["currency"] += total
            data["container"]["bugs"] = {}
            data["bugs"] = 0

            self.selling = False

            container_manager.load_bugs(container_bugs, self.load_scaled, bugs_list, self.Scale, Bug, data, screen_height, self.Scale)
            popups.append(PopupText((screen.get_width() / 2, self.Scale(200)), f"+{total:,} Insectra", font("Regular", 40), (0, 255, 0), 180))

    def get_phone_image(self):
        if self.sell_frame == 0:
            return self.sell_frame_one

        return self.sell_frame_two