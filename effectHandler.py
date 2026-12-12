#!!!! Add UI Part

class Effect:
    def __init__(self, name, config):
        self.name = name
        self.type = config["type"]
        self.stat = config["stat"]
        self.mode = config["mode"] # "multi" or "add"
        self.value = config["value"]
        self.duration = config["duration"]
        self.timer = 0
        self.stacks = 0

    @property
    def is_active(self):
        return self.stacks > 0

    @property
    def remaining_time(self):
        return self.timer / 1000

    def trigger(self):
        if self.type == "stacking":
            self.stacks += 1
        else:
            self.stacks = 1

        self.timer = self.duration

    def update(self, dt):
        if not self.active: return

        self.timer -= dt
        if self.timer <= 0:
            self.stacks = 0
            self.timer = 0

    def bonus(self):
        if self.mode == "multi":
            return 1 + (self.value - 1) * self.stacks, 0
        return 1, self.value * self.stacks

    def clear(self):
        self.stacks = 0
        self.timer = 0

class EffectManager:
    def __init__(self, effects_list):
        self.effects = {name: Effect(name, config) for name, config in effects_list.items()}

    def trigger(self, name):
        self.effects[name].trigger()

    def update(self, dt):
        for effect in self.effects.values():
            effect.update(dt)

    def get(self, stat, base):
        mult, add = 1, 0

        for effect in self.effects.values():
            if effect.active and effect.stat == stat:
                m, a = effect.bonus()
                mult *= m
                add += a

        return base * mult + add

    def is_active(self, name):
        return self.effects[name].is_active

    def stacks(self, name):
        return self.effects[name].stacks

    def remaining_time(self, name):
        return self.effects[name].remaining_time

    def clear(self, name):
        self.effects[name].clear()

    def clearAll(self):
        for effect in self.effects.values():
            effect.clear()