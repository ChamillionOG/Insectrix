class GameEvent:
    def __init__(self, name, interval, duration, purchase, uses_effect):
        self.name = name
        self.interval = interval
        self.duration = duration
        self.purchase = purchase
        self.uses_effect = uses_effect

        self.timer = 0
        self.active_timer = 0

        self.active = False

class EventHandler:
    def __init__(self):
        self.events = {
            "pollen_storm": GameEvent(
                "pollen_storm",
                interval=15,
                duration=15,
                purchase="Pollen Storm",
                uses_effect=True
            ),

            "flower": GameEvent(
                "flower",
                interval=600,
                duration=10,
                purchase="Frolicking Flowers",
                uses_effect=False
            )
        }

    def update(self, dt, effect_manager, data):
        for event in self.events.values():
            if event.purchase and not data["purchases"].get(event.purchase):
                continue

            if event.uses_effect:
                if effect_manager.is_active(event.name):
                    continue

                event.timer += dt
                if event.timer >= event.interval:
                    effect_manager.trigger(event.name, data)
                    event.timer = 0
            else:
                if event.active:
                    event.active_timer += dt
                    if event.active_timer >= event.duration:
                        event.active = False
                        event.active_timer = 0
                else:
                    event.timer += dt
                    if event.timer >= event.interval:
                        event.active = True
                        event.timer = 0

    def is_active(self, name, effect_manager=None):
        event = self.events[name]

        if event.uses_effect:
            return effect_manager.is_active(event.name)

        return event.active