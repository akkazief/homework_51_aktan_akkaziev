import random


class Cat:
    AVATAR_HAPPY = "images/happy.jpg"
    AVATAR_NEUTRAL = "images/normal.jpg"
    AVATAR_SAD = "images/sad.jpg"
    AVATAR_ANGRY = "images/angry.jpg"
    AVATAR_SLEEPING = "images/sleeping.jpg"

    def __init__(self, name):
        self.name = name
        self.age = 1
        self.satiety = 40
        self.happiness = 40
        self.is_sleeping = False
        self.message = f"{name} ожидает действий "

    @staticmethod
    def _range(value) :
        return max(0, min(100, value))

    def feed(self):
        if self.is_sleeping:
            self.message = f"{self.name} спящего кота не покормить"
            return

        self.satiety += 15
        self.happiness += 5

        if self.satiety > 100:
            self.happiness -= 30
            self.message = f"{self.name} уже живот болит"
        else:
            self.message = f"{self.name} поел"

        self.satiety = self._range(self.satiety)
        self.happiness = self._range(self.happiness)

    def play(self):

        if self.is_sleeping:
            self.is_sleeping = False
            self.happiness -= 5
            self.happiness = self._range(self.happiness)
            self.message = f"{self.name} проснулся"
            return

        if random.randint(1, 3) == 1:
            self.happiness = 0
            self.satiety -= 10
            self.satiety = self._range(self.satiety)
            self.message = f"{self.name} разозлился! "
        else:
            self.happiness += 15
            self.satiety -= 10
            self.happiness = self._range(self.happiness)
            self.satiety = self._range(self.satiety)
            self.message = f"{self.name} поиграл "

    def sleep(self):
        if self.is_sleeping:
            self.message = f"{self.name} уже спит "
            return
        self.is_sleeping = True
        self.satiety = self._range(self.satiety + 5)
        self.happiness = self._range(self.happiness + 10)
        self.message = f"{self.name} дрыхнет"

    @property
    def avatar(self):
        if self.is_sleeping:
            return self.AVATAR_SLEEPING
        if self.happiness == 0:
            return self.AVATAR_ANGRY
        if self.happiness >= 70:
            return self.AVATAR_HAPPY
        if self.happiness >= 35:
            return self.AVATAR_NEUTRAL
        return self.AVATAR_SAD

    @property
    def status_label(self):
        if self.is_sleeping:
            return "спит"
        if self.happiness == 0:
            return "в ярости"
        if self.happiness >= 70:
            return "счастлив"
        if self.happiness >= 35:
            return "не жалуется"
        return "офигевает от грусти"

    def to_dict(self):
        return {
            "name": self.name,
            "age": self.age,
            "satiety": self.satiety,
            "happiness": self.happiness,
            "is_sleeping": self.is_sleeping,
            "avatar": self.avatar,
            "status": self.status_label,
            "message": self.message,
        }
