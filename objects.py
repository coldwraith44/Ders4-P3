import images


class Gun:
    def __init__(self, name, hit_speed, reload, ammo, damage, deflection, reach, projectile_speed):
        self.name = name
        self.hit_speed = hit_speed
        self.reload = reload
        self.ammo = ammo
        self.damage = damage
        self.deflection = deflection
        self.reach = reach
        self.projectile_speed = projectile_speed


M249 = Gun("m249", 0.17, 2.3, 25, 21, 8, 660, 19)
P90 = Gun("p90", 0.03, 2, 24, 5, 4, 460, 25)
M4A1 = Gun("m4a1", 0.11, 2, 44, 15, 2, 610, 15)


class Entity:
    def __init__(self, hp, movement_speed, damage, hit_speed, reach, projectile_speed, locate, name, image, score):
        self.hp = hp
        self.speed = movement_speed
        self.damage = damage
        self.hit_speed = hit_speed
        self.reach = reach
        self.projectile_speed = projectile_speed
        self.locate = locate
        self.name = name
        self.image = image
        self.score = score


Robot1 = Entity(25, 3, 2, 0.7, 130,
                1, [5, 5], 1, images.robot1_walking1_left, 0.5)
Robot2 = Entity(120, 1, 10, 2, 240,
                2, [720, 5], 2, images.robot2_walking1_left, 0.8)
Robot3 = Entity(100, 1, 15, 2.5, 300,
                "A", [0, 600], 3, images.robot3_walking1_left, 1.3)
Robot4 = Entity(300, 1, 33, 2, 350,
                3, [600, 600], 4, images.robot4_walking1_left, 2)


class Soldier:
    def __init__(self, hp, movement_speed, locate, name, image, gun):
        self.hp = hp
        self.speed = movement_speed
        self.locate = locate
        self.name = name
        self.image = image
        self.gun = gun


soldier = Soldier(100, 2, [400, 400], "soldier",
                  images.soldier_running_right1, "m4a1")


class PowerUp:
    def __init__(self, heal, protection, velocity, duration, locate, chance, guns, image, name):
        self.heal = heal
        self.protection = protection
        self.velocity = velocity
        self.duration = duration
        self.locate = locate
        self.chance = chance
        self.guns = guns
        self.image = image
        self.name = name


healing = PowerUp(35, "A", "A", "A", [0, 0], 26, "A",
                  "heal_on_floor.png", "heal")
shield = PowerUp("A", 33, "A", 4, [0, 0], 26, "A",
                 "shield_on_floor.png", "shield")
speed = PowerUp("A", "A", 2, 3, [0, 0], 26, "A",
                "speed_boots_on_floor.png", "speed")
random_gun = PowerUp("A", "A", "A", "A", [0, 0], 22, ["spas12", "p90",
                                                      "m249", "m4a1"], None, "gun")


class Ability:
    def __init__(self, damage, cooldown, speed_minus):
        self.damage = damage
        self.cooldown = cooldown
        self.speed_minus = speed_minus


slow_bomb = Ability("A",  6, 0.5)
default_bomb = Ability(100, 10, 0.5)
