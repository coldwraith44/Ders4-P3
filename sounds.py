import pygame
import threading as th

pygame.init()

pygame.mixer.init()

countdown_3_2_1 = pygame.mixer.Sound("assets/sounds/3_2_1_countdown.mp3")

bomb_explode = pygame.mixer.Sound("assets/sounds/bomb_explode.mp3")

bullet_hit_robot = pygame.mixer.Sound("assets/sounds/bullet_hit_robot.mp3")

continuous_laser = pygame.mixer.Sound("assets/sounds/continuous_laser.mp3")

defeated = pygame.mixer.Sound("assets/sounds/defeated.mp3")

desert_wind = pygame.mixer.Sound("assets/sounds/desert_wind.mp3")

fireball_launched = pygame.mixer.Sound("assets/sounds/fireball_launched.mp3")

heal_up = pygame.mixer.Sound("assets/sounds/heal_up.mp3")

heavy_robot_walk = pygame.mixer.Sound("assets/sounds/heavy_robot_walk.mp3")

laser_launched = pygame.mixer.Sound("assets/sounds/laser_launched.mp3")

machine_gun = pygame.mixer.Sound("assets/sounds/machine_gun.mp3")

menu_button_click_touch = pygame.mixer.Sound("assets/sounds/menu_button_click_touch.mp3")

menu_music = pygame.mixer.Sound("assets/sounds/menu_music.mp3")

mini_robot_walk = pygame.mixer.Sound("assets/sounds/mini_robot_walk.mp3")

new_wave_started = pygame.mixer.Sound("assets/sounds/new_wave_started.mp3")

pickup = pygame.mixer.Sound("assets/sounds/pickup.mp3")

reload = pygame.mixer.Sound("assets/sounds/reload.mp3")

robot_destroyed = pygame.mixer.Sound("assets/sounds/robot_destroyed.mp3")

robot_spawn = pygame.mixer.Sound("assets/sounds/robot_spawn.mp3")

robot4_flying = pygame.mixer.Sound("assets/sounds/robot4_flying.mp3")

shield_activated = pygame.mixer.Sound("assets/sounds/shield_activated.mp3")

shotgun = pygame.mixer.Sound("assets/sounds/shotgun.mp3")

slow_bomb = pygame.mixer.Sound("assets/sounds/slow_bomb.mp3")

soldier_died = pygame.mixer.Sound("assets/sounds/soldier_died.mp3")

soldier_walking = pygame.mixer.Sound("assets/sounds/soldier_walking.mp3")

speed_boost = pygame.mixer.Sound("assets/sounds/speed_boost.mp3")

sound_channels = {}


def _play_sound(sound):
    channel = sound.play()
    if sound not in sound_channels:
        sound_channels[sound] = []
    sound_channels[sound].append(channel)


def play(sound):
    th.Thread(target=_play_sound, args=(sound,)).start()


def stop(sound):
    if sound in sound_channels:
        for channel in sound_channels[sound]:
            if channel is not None:
                channel.stop()
        del sound_channels[sound]

