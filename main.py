import pygame
import images
import sys
import random
import time
import sounds
from objects import (M4A1, M249, P90, slow_bomb, default_bomb,
                     soldier, Entity, PowerUp)
import copy
import math

pygame.mixer.init()
pygame.init()
pygame.font.init()

writing_color = (230, 224, 205)

screen_width = 800
screen_height = 750
game_name = "Last Soldier Standing"
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption(game_name)
pygame.display.set_icon(images.icon)

fog_r, fog_g, fog_b = 255, 255, 255
fog_alpha = 19
fog_timer = time.time()
fog_effect_left = []
fog_locates_left = []
fog_effect_right = []
fog_locates_right = []

damaged_r, damaged_g, damaged_b = 255, 0, 0
damaged_alpha = 100
damaged_filter = pygame.Surface((screen_width, screen_height), pygame.SRCALPHA)
damaged_filter.fill((damaged_r, damaged_g, damaged_b, damaged_alpha))

game = False
menu = True
play_game = False

default_fps = 60
default_volume = 1
fps = 60
volume = 1
all_sounds = [sounds.countdown_3_2_1, sounds.bomb_explode, sounds.bullet_hit_robot,
              sounds.continuous_laser, sounds.defeated, sounds.desert_wind,
              sounds.fireball_launched, sounds.heal_up, sounds.heavy_robot_walk,
              sounds.laser_launched, sounds.machine_gun, sounds.menu_button_click_touch,
              sounds.menu_music, sounds.mini_robot_walk, sounds.new_wave_started, sounds.pickup,
              sounds.reload, sounds.robot_destroyed,sounds.robot_spawn, sounds.robot4_flying,
              sounds.shield_activated, sounds.shotgun, sounds.slow_bomb, sounds.soldier_died,
              sounds.soldier_walking, sounds.speed_boost]
for values in all_sounds:
    pygame.mixer.Sound.set_volume(values, volume)

default_menu = True
options_menu = False
play_menu = False
quit_menu = False
mission_menu = False

menu_music_timer = time.time() - 15
menu_click_delay = time.time()

fps_x, fps_y = 582, 383
sound_x, sound_y = 582, 271
first_locate = 0
old_sound = 0
old_fps = 0

fps_secure = True
sound_secure = True
game_options = False

play_button_control = False
options_button_control = False
quit_button_control = False
mission_button_control = False
survival_button_control = False
play_back_button_control = False
quit_yes_button_control = False
quit_no_button_control = False
options_back_button_control = False
default_settings_button_control = False
options_quit_button_control = False
mute_button_control = False
sound_bar_control = False
fps_bar_control = False

countdown321_counter = 1
wave_count = 1
wave_timer = time.time()
countdown321_timer = time.time()
desert_wind_timer = time.time() - 9
font1 = pygame.font.SysFont("Courier New", 205, bold=True)
font2 = pygame.font.SysFont("Courier New", 40, bold=True)
font3 = pygame.font.SysFont("Courier New", 35, bold=True)
font4 = pygame.font.SysFont("Courier New", 25, bold=True)
font5 = pygame.font.SysFont("Courier New", 35, bold=True)
start_1 = font1.render("1", True, (255, 0, 0))
start_2 = font1.render("2", True, (255, 80, 0))
start_3 = font1.render("3", True, (255, 120, 0))
gap_avoid_timer = time.time()
avoided_time = 0
once = True
time_gap = False
gun_stats = None
soldier_speed = None
robots = []
objects = []
slow_bomb_cooldown = slow_bomb.cooldown
default_bomb_cooldown = default_bomb.cooldown
default_bomb_timer = time.time()
slow_bomb_timer = time.time()
default_bomb_ready = False
slow_bomb_ready = False
soldier_stats = copy.copy(soldier)
animation1 = time.time()
counter_1 = 0
animation2 = time.time()
counter_2 = 0
animation3 = time.time()
counter_3 = 0
animation4 = time.time()
counter_4 = 0
animation5 = time.time()
counter_5 = 0
animation6 = time.time()
counter_6 = 0
animation7 = time.time()
counter_7 = 0
animation8 = time.time()
counter_8 = 0
animation9 = time.time()
counter_9 = 0
animation10 = time.time()
counter_10 = 0
counter_11 = 0
counter_12 = 0
animation11 = time.time()
animation12 = time.time()
animation13 = time.time()
animation14 = time.time()
animation15 = time.time()
animation16 = time.time()
animation17 = time.time()
animation18 = time.time()
animation19 = time.time()
animation20 = time.time()
animation21 = time.time()
animation22 = time.time()
animation23 = time.time()
animation24 = time.time()
animation25 = time.time()
robot_bullets1 = []
robot_bullets2 = []
robot_bullets3 = []
robot_bullets4 = []
last_direction = "right"
score = 0
bomb_x = 0
bomb_y = 0
slow_x = 0
slow_y = 0
slowed = False
exploded = False
night = False
speed = False
shield = False
bullets = []
new_x = 0
new_y = 0
once2 = True
wave_duration = 25
robot_walk_count = 0
while menu:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    clock = time.time()
    key = pygame.key.get_pressed()
    mouse = pygame.mouse.get_pos()
    mouse_press = pygame.mouse.get_pressed()
    mouse_x, mouse_y = pygame.mouse.get_pos()

    if game_options:
        avoided_time = clock - gap_avoid_timer

    if clock - menu_music_timer > 15:
        sounds.play(sounds.menu_music)
        menu_music_timer = clock

    if default_menu:
        screen.blit(images.menu, (0, 0))

        button_r, button_g, button_b = 255, 255, 255
        button_alpha = 100
        button_filter = pygame.Surface((312, 98), pygame.SRCALPHA)
        button_filter.fill((button_r, button_g, button_b, button_alpha))

        play_button = pygame.Rect(370, 328, 312, 98)
        options_button = pygame.Rect(370, 442, 312, 98)
        quit_button = pygame.Rect(370, 562, 312, 98)

        if play_button.collidepoint(mouse) and not play_button_control:
            play_button_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not play_button.collidepoint(mouse):
            play_button_control = False

        if options_button.collidepoint(mouse) and not options_button_control:
            options_button_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not options_button.collidepoint(mouse):
            options_button_control = False

        if quit_button.collidepoint(mouse) and not quit_button_control:
            quit_button_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not quit_button.collidepoint(mouse):
            quit_button_control = False

        if play_button.collidepoint(mouse):
            screen.blit(button_filter, (370, 328))

        if options_button.collidepoint(mouse):
            screen.blit(button_filter, (370, 442))

        if quit_button.collidepoint(mouse):
            screen.blit(button_filter, (370, 562))

        if mouse_press[0] and clock - menu_click_delay > 0.25:
            if play_button.collidepoint(mouse):
                play_menu = True
                default_menu = False
                sounds.play(sounds.menu_button_click_touch)
                menu_click_delay = clock

        if mouse_press[0] and clock - menu_click_delay > 0.25:
            if options_button.collidepoint(mouse):
                options_menu = True
                default_menu = False
                sounds.play(sounds.menu_button_click_touch)
                menu_click_delay = clock

        if mouse_press[0] and clock - menu_click_delay > 0.25:
            if quit_button.collidepoint(mouse):
                quit_menu = True
                default_menu = False
                sounds.play(sounds.menu_button_click_touch)
                menu_click_delay = clock

    if play_menu:
        screen.blit(images.play_menu, (0, 0))

        button2_r, button2_g, button2_b = 255, 255, 255
        button2_alpha = 100
        button2_filter = pygame.Surface((382, 115), pygame.SRCALPHA)
        button2_filter.fill((button2_r, button2_g, button2_b, button2_alpha))

        mission_button = pygame.Rect(353, 285, 382, 115)
        survival_button = pygame.Rect(353, 422, 382, 115)
        play_back_button = pygame.Rect(353, 557, 382, 115)

        if mission_button.collidepoint(mouse) and not mission_button_control:
            mission_button_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not mission_button.collidepoint(mouse):
            mission_button_control = False

        if survival_button.collidepoint(mouse) and not survival_button_control:
            survival_button_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not survival_button.collidepoint(mouse):
            survival_button_control = False

        if play_back_button.collidepoint(mouse) and not play_back_button_control:
            play_back_button_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not play_back_button.collidepoint(mouse):
            play_back_button_control = False

        if mission_button.collidepoint(mouse):
            screen.blit(button2_filter, (353, 285))

        if survival_button.collidepoint(mouse):
            screen.blit(button2_filter, (353, 422))

        if play_back_button.collidepoint(mouse):
            screen.blit(button2_filter, (353, 557))

        if mouse_press[0] and clock - menu_click_delay > 0.25:
            if mission_button.collidepoint(mouse):
                sounds.play(sounds.menu_button_click_touch)
                menu_click_delay = clock

        if mouse_press[0] and clock - menu_click_delay > 0.25:
            if survival_button.collidepoint(mouse):
                play_menu = False
                game = True
                game_options = True
                sounds.play(sounds.menu_button_click_touch)
                menu_click_delay = clock

        if mouse_press[0] and clock - menu_click_delay > 0.25:
            if play_back_button.collidepoint(mouse):
                play_menu = False
                default_menu = True
                sounds.play(sounds.menu_button_click_touch)
                menu_click_delay = clock

    if quit_menu:
        if not game_options:
            screen.blit(images.menu, (0, 0))
        if game_options:
            screen.fill((12, 12, 12))
        screen.blit(images.quit_confirm, (150, 160))

        button3_r, button3_g, button3_b = 255, 255, 255
        button3_alpha = 100
        button3_filter = pygame.Surface((391-228, 499-424), pygame.SRCALPHA)
        button3_filter.fill((button3_r, button3_g, button3_b, button3_alpha))

        quit_yes_button = pygame.Rect(228, 424, 391-228, 499-424)
        quit_no_button = pygame.Rect(412, 425, 391-228, 499-424)

        if quit_yes_button.collidepoint(mouse) and not quit_yes_button_control:
            quit_yes_button_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not quit_yes_button.collidepoint(mouse):
            quit_yes_button_control = False

        if quit_no_button.collidepoint(mouse) and not quit_no_button_control:
            quit_no_button_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not quit_no_button.collidepoint(mouse):
            quit_no_button_control = False

        if quit_yes_button.collidepoint(mouse):
            screen.blit(button3_filter, (228, 424))

        if quit_no_button.collidepoint(mouse):
            screen.blit(button3_filter, (413, 424))

        if mouse_press[0] and clock - menu_click_delay > 0.25:
            if quit_no_button.collidepoint(mouse):
                if not game_options:
                    quit_menu = False
                    default_menu = True
                    sounds.play(sounds.menu_button_click_touch)
                    menu_click_delay = clock
                if game_options:
                    game = True
                    sounds.play(sounds.menu_button_click_touch)
                    pygame.mixer.stop()
                    desert_wind_timer = time.time() - 10
                    menu_click_delay = clock

        if mouse_press[0] and clock - menu_click_delay > 0.25:
            if quit_yes_button.collidepoint(mouse):
                if not game_options:
                    quit_menu = False
                    menu = False
                    sounds.play(sounds.menu_button_click_touch)
                    pygame.quit()
                    sys.exit()
                if game_options:
                    game = False
                    game_options = False
                    quit_menu = False
                    default_menu = True
                    once = True
                    play_game = False
                    avoided_time = 0
                    sounds.play(sounds.menu_button_click_touch)
                    menu_click_delay = clock

    if options_menu:
        screen.blit(images.options_menu, (0, 0))
        screen.blit(images.sliding_tool, (sound_x, sound_y))
        screen.blit(images.sliding_tool, (fps_x, fps_y))

        max_bar = 582
        min_bar = 335
        current_voice = (sound_x - min_bar) * 1/247
        current_fps = (fps_x - min_bar) * 60/247
        fps = current_fps
        volume = current_voice

        if fps_x > max_bar:
            fps_x = max_bar
        if fps_x < min_bar:
            fps_x = min_bar

        if sound_x > max_bar:
            sound_x = max_bar
        if sound_x < min_bar:
            sound_x = min_bar

        all_sounds = [sounds.countdown_3_2_1, sounds.bomb_explode, sounds.bullet_hit_robot,
                      sounds.continuous_laser, sounds.defeated, sounds.desert_wind,
                      sounds.fireball_launched, sounds.heal_up, sounds.heavy_robot_walk,
                      sounds.laser_launched, sounds.machine_gun, sounds.menu_button_click_touch,
                      sounds.menu_music, sounds.mini_robot_walk, sounds.new_wave_started, sounds.pickup,
                      sounds.reload, sounds.robot_destroyed, sounds.robot_spawn, sounds.robot4_flying,
                      sounds.shield_activated, sounds.shotgun, sounds.slow_bomb, sounds.soldier_died,
                      sounds.soldier_walking, sounds.speed_boost]
        for values in all_sounds:
            pygame.mixer.Sound.set_volume(values, volume)

        pygame.draw.rect(screen, (88, 88, 88), (335, 276, sound_x - min_bar, 20))
        pygame.draw.rect(screen, (88, 88, 88), (335, 387, fps_x - min_bar, 20))

        button4_r, button4_g, button4_b = 255, 255, 255
        button4_alpha = 100
        button4_filter = pygame.Surface((231, 83), pygame.SRCALPHA)
        button4_filter.fill((button4_r, button4_g, button4_b, button4_alpha))
        button5_filter = pygame.Surface((473, 83), pygame.SRCALPHA)
        button5_filter.fill((button4_r, button4_g, button4_b, button4_alpha))
        button6_filter = pygame.Surface((133, 89), pygame.SRCALPHA)
        button6_filter.fill((button4_r, button4_g, button4_b, button4_alpha))
        button7_filter = pygame.Surface((20, 30), pygame.SRCALPHA)
        button7_filter.fill((button4_r, button4_g, button4_b, button4_alpha))

        options_back_button = pygame.Rect(43, 459, 231, 83)
        default_settings_button = pygame.Rect(286, 459, 473, 83)
        options_quit_button = pygame.Rect(43, 551, 232, 83)
        mute_button = pygame.Rect(614, 241, 133, 89)
        sound_bar = pygame.Rect(sound_x, sound_y, 20, 30)
        fps_bar = pygame.Rect(fps_x, fps_y, 20, 30)

        if options_back_button.collidepoint(mouse) and not options_back_button_control:
            options_back_button_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not options_back_button.collidepoint(mouse):
            options_back_button_control = False

        if default_settings_button.collidepoint(mouse) and not default_settings_button_control:
            default_settings_button_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not default_settings_button.collidepoint(mouse):
            default_settings_button_control = False

        if options_quit_button.collidepoint(mouse) and not options_quit_button_control:
            options_quit_button_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not options_quit_button.collidepoint(mouse):
            options_quit_button_control = False

        if mute_button.collidepoint(mouse) and not mute_button_control:
            mute_button_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not mute_button.collidepoint(mouse):
            mute_button_control = False

        if mute_button.collidepoint(mouse) and not mute_button_control:
            mute_button_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not mute_button.collidepoint(mouse):
            mute_button_control = False

        if sound_bar.collidepoint(mouse) and not sound_bar_control:
            sound_bar_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not sound_bar.collidepoint(mouse):
            sound_bar_control = False

        if fps_bar.collidepoint(mouse) and not fps_bar_control:
            fps_bar_control = True
            sounds.play(sounds.menu_button_click_touch)
        if not fps_bar.collidepoint(mouse):
            fps_bar_control = False

        if options_back_button.collidepoint(mouse):
            screen.blit(button4_filter, (43, 459))

        if default_settings_button.collidepoint(mouse):
            screen.blit(button5_filter, (286, 459))

        if options_quit_button.collidepoint(mouse):
            screen.blit(button4_filter, (43, 551))

        if mute_button.collidepoint(mouse):
            screen.blit(button6_filter, (614, 241))

        if sound_bar.collidepoint(mouse):
            screen.blit(button7_filter, (sound_x, sound_y))

        if fps_bar.collidepoint(mouse):
            screen.blit(button7_filter, (fps_x, fps_y))

        if mouse_press[0] and clock - menu_click_delay > 0.25:
            if options_back_button.collidepoint(mouse):
                if game_options:
                    game = True
                    pygame.mixer.stop()
                    desert_wind_timer = time.time() - 9
                if not game_options:
                    default_menu = True
                    options_menu = False
                sounds.play(sounds.menu_button_click_touch)
                menu_click_delay = clock

        if mouse_press[0] and clock - menu_click_delay > 0.25:
            if default_settings_button.collidepoint(mouse):
                fps_x = 582
                sound_x = 582
                sounds.play(sounds.menu_button_click_touch)
                menu_click_delay = clock

        if mouse_press[0] and clock - menu_click_delay > 0.25:
            if options_quit_button.collidepoint(mouse):
                if not game_options:
                    default_menu = True
                    options_menu = False
                if game_options:
                    quit_menu = True
                    options_menu = False
                menu_click_delay = clock
                sounds.play(sounds.menu_button_click_touch)

        if mouse_press[0] and clock - menu_click_delay > 0.25:
            if mute_button.collidepoint(mouse):
                sound_x = min_bar
                menu_click_delay = clock
                sounds.play(sounds.menu_button_click_touch)

        if mouse_press[0]:
            if fps_bar.collidepoint(mouse):
                if fps_secure:
                    first_locate = mouse_x
                    old_fps = fps_x
                    fps_secure = False

                gap = mouse_x - first_locate
                fps_x = old_fps + gap
        else:
            fps_secure = True

        if mouse_press[0]:
            if sound_bar.collidepoint(mouse):
                if sound_secure:
                    first_locate = mouse_x
                    old_sound = sound_x
                    sound_secure = False

                gap = mouse_x - first_locate
                sound_x = old_sound + gap
        else:
            sound_secure = True

    while game:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        screen.blit(images.survival_map, (0, 0))
        clock2 = time.time()
        mouse = pygame.mouse.get_pos()
        mouse_x, mouse_y = pygame.mouse.get_pos()
        mouse_press = pygame.mouse.get_pressed()
        key = pygame.key.get_pressed()

        if once:
            pygame.mixer.stop()
            sounds.play(sounds.countdown_3_2_1)
            countdown321_timer = time.time()
            fog_timer = time.time() - 5
            desert_wind_timer = time.time() - 6
            wave_timer = time.time()
            default_bomb_timer = time.time() + 4
            slow_bomb_timer = time.time() + 4
            countdown321_counter = 1
            wave_count = 1
            robots = [(Entity(25, 3, 2, 0.7, 130, 1,
                              [5, 50], 1, images.robot1_walking1_left, 0.5)),
                      (Entity(25, 3, 2, 0.7, 130, 1,
                              [600, 50], 1, images.robot1_walking1_left, 0.5)),
                      (Entity(25, 3, 2, 0.7, 130, 1,
                              [5, 600], 1, images.robot1_walking1_left, 0.5)),
                      (Entity(25, 3, 2, 0.7, 130, 1,
                              [600, 600], 1, images.robot1_walking1_left, 0.5))
                      ]

            objects = []
            bullets = []
            robot_bullets = []
            slow_bomb_cooldown = copy.copy(slow_bomb).cooldown
            default_bomb_cooldown = copy.copy(default_bomb).cooldown
            score = 0
            fog_effect_left = []
            fog_locates_left = []
            fog_effect_right = []
            fog_locates_right = []
            soldier_stats = copy.copy(soldier)
            gun_stats = copy.copy(M249)
            wave_duration = 15
            once = False
            once2 = True

        if not play_game:
            if countdown321_counter == 3:
                screen.blit(start_1, (330, 260))
            if countdown321_counter == 2:
                screen.blit(start_2, (330, 260))
            if countdown321_counter == 1:
                screen.blit(start_3, (330, 260))
            if countdown321_counter == 4:
                play_game = True
                wave_timer = time.time()

            if clock2 - countdown321_timer > 1.06:
                countdown321_timer = clock2
                countdown321_counter += 1

        if play_game:
            def touch(image_1, image_2, a1, b1, a2, b2):
                image_1_rect = image_1.get_rect(topleft=(a1, b1))
                image_1_mask = pygame.mask.from_surface(image_1)
                image_2_rect = image_2.get_rect(topleft=(a2, b2))
                image_2_mask = pygame.mask.from_surface(image_2)
                offset = (image_2_rect.x - image_1_rect.x, image_2_rect.y - image_1_rect.y)

                if image_1_mask.overlap(image_2_mask, offset):
                    return True
                else:
                    return False

            if clock2 - desert_wind_timer > 10:
                sounds.play(sounds.desert_wind)
                desert_wind_timer = time.time()

            if time_gap:
                wave_timer += avoided_time
                default_bomb_timer += avoided_time
                slow_bomb_timer += avoided_time
                time_gap = False
                avoided_time = 0

            wave_time = clock2 - wave_timer
            if wave_time > wave_duration:
                wave_count += 1
                score += 0.1 * wave_count
                wave_duration -= wave_duration * 20/100
                if wave_duration < 9:
                    wave_duration = 9
                if wave_count % 2 == 1:
                    robots.append(Entity(25, 3, 2, 0.7, 130, 1,
                                         [5, 50], 1, images.robot1_walking1_left, 0.5))
                    robots.append(Entity(120, 1, 10, 2, 240,
                                         2, [600, 50], 2, images.robot2_walking1_left, 0.8))
                    robots.append(Entity(25, 3, 2, 0.7, 130, 1,
                                         [600, 600], 1, images.robot1_walking1_left, 0.5))
                    robots.append(Entity(120, 1, 10, 2, 240,
                                         2, [5, 600], 2, images.robot2_walking1_left, 0.8))
                else:
                    robots.append(Entity(25, 3, 2, 0.7, 130, 1,
                                         [5, 50], 1, images.robot1_walking1_left, 0.5))
                    robots.append(Entity(120, 1, 10, 2, 240,
                                         2, [600, 50], 2, images.robot2_walking1_left, 0.8))
                    robots.append(Entity(300, 1, 33, 2, 350,
                                         3, [600, 600], 4, images.robot4_walking1_left, 2))
                    robots.append(Entity(100, 1, 15, 2, 300,
                                         "A", [5, 600], 3, images.robot3_walking1_left, 1.3))
                sounds.play(sounds.robot_spawn)
                sounds.play(sounds.new_wave_started)
                wave_timer = time.time()

            wave_time_text = font3.render(str(f"Time:{int((wave_duration - (wave_time // 1)))}s"), True, (255, 255, 255))
            screen.blit(wave_time_text, (5, 60))

            hp_text = font2.render(str(soldier_stats.hp), True, (255, 255, 255))
            screen.blit(hp_text, (60, 690))

            bullet_text = font2.render(str(gun_stats.ammo), True, (255, 255, 255))
            screen.blit(bullet_text, (193, 690))

            wave_text = font2.render(str(f"Wave: {wave_count}"), True, (255, 255, 100))
            screen.blit(wave_text, (5, 5))

            score_text = font5.render(str(f"Score:{int(score)}"), True, (255, 255, 100))
            screen.blit(score_text, (585, 5))

            screen.blit(images.hearth, (0, 680))
            screen.blit(images.bullet_icon, (130, 670))
            screen.blit(images.default_bomb, (670, 690))
            screen.blit(images.slow_bomb, (740, 690))

            left_time_default_bomb = clock2 - default_bomb_timer
            if left_time_default_bomb > default_bomb_cooldown:
                default_bomb_ready = True
            else:
                default_bomb_ready = False
            if default_bomb_ready:
                default_bomb_cooldown_text = font4.render("",
                                                          True, (255, 255, 255))
            else:
                default_bomb_cooldown_text = font4.render(str(f"{int(default_bomb_cooldown - left_time_default_bomb)}"),
                                                          True, (255, 255, 255))
            screen.blit(default_bomb_cooldown_text, (675, 725))

            left_time_slow_bomb = clock2 - slow_bomb_timer
            if left_time_slow_bomb > slow_bomb_cooldown:
                slow_bomb_ready = True
            else:
                slow_bomb_ready = False
            if slow_bomb_ready:
                slow_bomb_cooldown_text = font4.render("",
                                                       True, (255, 255, 255))
            else:
                slow_bomb_cooldown_text = font4.render(str(f"{int(slow_bomb_cooldown - left_time_slow_bomb)}"),
                                                       True, (255, 255, 255))
            screen.blit(slow_bomb_cooldown_text, (745, 725))

            if gun_stats.name == "m4a1":
                screen.blit(images.M4A1_inventory, (600, 690))
            if gun_stats.name == "m249":
                screen.blit(images.M249_inventory, (600, 690))
            if gun_stats.name == "p90":
                screen.blit(images.P90_inventory, (600, 690))

            if key[pygame.K_LSHIFT]:
                if last_direction == "right":
                    soldier_stats.image = images.soldier_crouched_right.convert_alpha()
                if last_direction == "left":
                    soldier_stats.image = images.soldier_crouched_left.convert_alpha()

            if key[pygame.K_a] and not key[pygame.K_d] and soldier_stats.locate[0] > -16:
                soldier_stats.locate[0] -= soldier_stats.speed
                if clock2 - animation1 > 0.2:
                    counter_1 += 1
                    animation1 = time.time()
                    if counter_1 == 9:
                        counter_1 = 1
                if counter_1 % 2 == 1:
                    soldier_stats.image = images.soldier_running_left1.convert_alpha()
                else:
                    soldier_stats.image = images.soldier_running_left2.convert_alpha()
                last_direction = "left"

                if clock2 - animation6 > 4:
                    sounds.play(sounds.soldier_walking)
                    animation6 = time.time()

            if key[pygame.K_s] and not key[pygame.K_w] and soldier_stats.locate[1] < 750-73:
                soldier_stats.locate[1] += soldier_stats.speed
                if clock2 - animation2 > 0.2:
                    counter_2 += 1
                    animation2 = time.time()
                    if counter_2 == 9:
                        counter_2 = 1

                if last_direction == "left":
                    if counter_2 % 2 == 1:
                        soldier_stats.image = images.soldier_running_left1.convert_alpha()
                    else:
                        soldier_stats.image = images.soldier_running_left2.convert_alpha()
                if last_direction == "right":
                    if counter_2 % 2 == 1:
                        soldier_stats.image = images.soldier_running_right1.convert_alpha()
                    else:
                        soldier_stats.image = images.soldier_running_right2.convert_alpha()
                if clock2 - animation6 > 4:
                    sounds.play(sounds.soldier_walking)
                    animation6 = time.time()

            if key[pygame.K_d] and not key[pygame.K_a] and soldier_stats.locate[0] < 733:
                soldier_stats.locate[0] += soldier_stats.speed
                if clock2 - animation3 > 0.2:
                    counter_3 += 1
                    animation3 = time.time()
                    if counter_3 == 9:
                        counter_3 = 1
                if counter_3 % 2 == 1:
                    soldier_stats.image = images.soldier_running_right1.convert_alpha()
                else:
                    soldier_stats.image = images.soldier_running_right2.convert_alpha()
                last_direction = "right"
                if clock2 - animation6 > 4:
                    sounds.play(sounds.soldier_walking)
                    animation6 = time.time()

            if key[pygame.K_w] and not key[pygame.K_s] and soldier_stats.locate[1] > 0:
                soldier_stats.locate[1] -= soldier_stats.speed
                if clock2 - animation4 > 0.2:
                    counter_4 += 1
                    animation4 = time.time()
                    if counter_4 == 9:
                        counter_4 = 1

                if last_direction == "left":
                    if counter_4 % 2 == 1:
                        soldier_stats.image = images.soldier_running_left1.convert_alpha()
                    else:
                        soldier_stats.image = images.soldier_running_left2.convert_alpha()
                if last_direction == "right":
                    if counter_4 % 2 == 1:
                        soldier_stats.image = images.soldier_running_right1.convert_alpha()
                    else:
                        soldier_stats.image = images.soldier_running_right2.convert_alpha()
                if clock2 - animation6 > 4:
                    sounds.play(sounds.soldier_walking)
                    animation6 = time.time()

            if (not key[pygame.K_a] and not key[pygame.K_s] and not key[pygame.K_d] and not key[pygame.K_w]
                    and not key[pygame.K_LSHIFT]):
                if clock2 - animation5 > 0.4:
                    counter_5 += 1
                    animation5 = time.time()
                    if counter_5 == 9:
                        counter_5 = 1

                if last_direction == "right":
                    if counter_5 % 2 == 1:
                        soldier_stats.image = images.soldier_standing_right1.convert_alpha()
                    else:
                        soldier_stats.image = images.soldier_standing_right2.convert_alpha()

                if last_direction == "left":
                    if counter_5 % 2 == 1:
                        soldier_stats.image = images.soldier_standing_left1.convert_alpha()
                    else:
                        soldier_stats.image = images.soldier_standing_left2.convert_alpha()
                sounds.stop(sounds.soldier_walking)
                animation6 = time.time() - 4

            if key[pygame.K_2]:
                if default_bomb_cooldown - left_time_default_bomb < 0:
                    default_bomb_timer = time.time()
                    sounds.play(sounds.bomb_explode)
                    animation7 = time.time()
                    bomb_x = soldier_stats.locate[0] - 20
                    bomb_y = soldier_stats.locate[1] - 10
                    exploded = True
                    bomb_img = images.default_bomb_effect.convert_alpha()
                    if len(robots) > 0:
                        for robot in robots:
                            robot_img = robot.image.convert_alpha()
                            if touch(bomb_img, robot_img, bomb_x, bomb_y, robot.locate[0], robot.locate[1]):
                                robot.hp -= default_bomb.damage

            if clock2 - animation7 < 2 and exploded:
                screen.blit(images.default_bomb_effect, (bomb_x,
                            bomb_y))

            else:
                exploded = False

            if key[pygame.K_3]:
                if slow_bomb_cooldown - left_time_slow_bomb < 0:
                    slow_bomb_timer = time.time()
                    sounds.play(sounds.slow_bomb)
                    animation8 = time.time()
                    slow_x = soldier_stats.locate[0] - 20
                    slow_y = soldier_stats.locate[1] - 10
                    slowed = True
                    slow_img = images.slow_bomb_effect.convert_alpha()
                    if len(robots) > 0:
                        for robot in robots:
                            robot_img = robot.image.convert_alpha()
                            if touch(slow_img, robot_img, slow_x, slow_y, robot.locate[0], robot.locate[1]):
                                robot.speed -= slow_bomb.speed_minus

            if clock2 - animation8 < 2 and slowed:
                screen.blit(images.slow_bomb_effect, (slow_x,
                            slow_y))
            else:
                slowed = False

            if len(robots) > 0:
                for robot in robots:
                    bar_length = 60
                    if robot.name == 1:
                        bar_length = 60
                    if robot.name == 2:
                        bar_length = 110
                    if robot.name == 3:
                        bar_length = 110
                    if robot.name == 4:
                        bar_length = 130

                    if robot.hp > 0:
                        max_hp = 0
                        if robot.name == 1:
                            max_hp = 25
                        if robot.name == 2:
                            max_hp = 120
                        if robot.name == 3:
                            max_hp = 100
                        if robot.name == 4:
                            max_hp = 300
                        pygame.draw.rect(screen, (0, 255, 0), (robot.locate[0], robot.locate[1]-15,
                                                               bar_length * (robot.hp/max_hp), 10))
                    else:
                        power_up_chance = random.randint(1, 2)
                        add_power_up = None
                        if power_up_chance == 1:
                            power_up_type = random.randint(1, 100)
                            if power_up_type <= 26:
                                add_power_up = PowerUp(25, "A", "A", "A", [robot.locate[0]+20, robot.locate[1]+20], 26, "A",
                                                       images.heal_on_floor.convert_alpha(), "heal")
                            if 27 <= power_up_type <= 60:
                                add_power_up = PowerUp("A", 33, "A", 4, [robot.locate[0]+20, robot.locate[1]+20], 26, "A",
                                                       images.shield_on_floor.convert_alpha(), "shield")
                            if 60 <= power_up_type <= 82:
                                add_power_up = PowerUp("A", "A", 2, 3, [robot.locate[0]+20, robot.locate[1]+20], 26, "A",
                                                       images.speed_boots_on_floor, "speed")
                            if 83 <= power_up_type <= 88:
                                add_power_up = PowerUp("A", "A", "A", "A", [robot.locate[0]+20, robot.locate[1]+20], 22, "A",
                                                       images.P90_on_floor.convert_alpha(), "p90")
                            if 89 <= power_up_type <= 94:
                                add_power_up = PowerUp("A", "A", "A", "A", [robot.locate[0]+20, robot.locate[1]+20], 22, "A",
                                                       images.M4A1_on_floor.convert_alpha(), "m4a1")
                            if 95 <= power_up_type <= 100:
                                add_power_up = PowerUp("A", "A", "A", "A", [robot.locate[0]+20, robot.locate[1]+20], 22, "A",
                                                       images.M249_on_floor.convert_alpha(), "m249")
                            objects.append(add_power_up)

                        sounds.play(sounds.robot_destroyed)
                        score += robot.score
                        index = robots.index(robot)
                        del robots[index]

            len_robots = len(robots)
            for robot in robots:
                distance1 = math.sqrt((soldier_stats.locate[0] - robot.locate[0])**2 + (soldier_stats.locate[1] - robot.locate[1])**2)
                if abs(distance1) > robot.reach:
                    robot_walking = True
                else:
                    robot_walking = False

                if robot_walking:
                    robot_walk_count += 1
                    dx = soldier_stats.locate[0] - robot.locate[0]
                    dy = soldier_stats.locate[1] - robot.locate[1]
                    length1 = (dx ** 2 + dy ** 2) ** 0.5

                    unit_dx = dx / length1
                    unit_dy = dy / length1
                    robot.locate[0] += unit_dx * robot.speed
                    robot.locate[1] += unit_dy * robot.speed
                    if clock2 - animation19 > 5:
                        sounds.play(sounds.heavy_robot_walk)
                        animation19 = time.time()
                    if robot.name == 1:
                        if soldier_stats.locate[0] > robot.locate[0]:
                            if clock2 - animation18 > 0.4:
                                counter_7 += 1
                                animation18 = time.time()
                            if counter_7 % 2 == 1:
                                robot.image = images.robot1_walking1_right.convert_alpha()
                            else:
                                robot.image = images.robot1_walking2_right.convert_alpha()
                        if soldier_stats.locate[0] <= robot.locate[0]:
                            if clock2 - animation18 > 0.4:
                                counter_7 += 1
                                animation18 = time.time()

                            if counter_7 % 2 == 1:
                                robot.image = images.robot1_walking1_left.convert_alpha()
                            else:
                                robot.image = images.robot1_walking2_left.convert_alpha()

                    if robot.name == 2:
                        if soldier_stats.locate[0] > robot.locate[0]:
                            if clock2 - animation18 > 0.4:
                                counter_7 += 1
                                animation18 = time.time()

                            if counter_7 % 2 == 1:
                                robot.image = images.robot2_walking1_right.convert_alpha()
                            else:
                                robot.image = images.robot2_walking2_right.convert_alpha()
                        if soldier_stats.locate[0] <= robot.locate[0]:
                            if clock2 - animation18 > 0.4:
                                counter_7 += 1
                                animation18 = time.time()

                            if counter_7 % 2 == 1:
                                robot.image = images.robot2_walking1_left.convert_alpha()
                            else:
                                robot.image = images.robot2_walking2_left.convert_alpha()

                    if robot.name == 3:
                        if soldier_stats.locate[0] > robot.locate[0]:
                            if clock2 - animation18 > 0.4:
                                counter_7 += 1
                                animation18 = time.time()

                            if counter_7 % 2 == 1:
                                robot.image = images.robot3_walking1_right.convert_alpha()
                            else:
                                robot.image = images.robot3_walking2_right.convert_alpha()
                        if soldier_stats.locate[0] <= robot.locate[0]:
                            if clock2 - animation18 > 0.4:
                                counter_7 += 1
                                animation18 = time.time()

                            if counter_7 % 2 == 1:
                                robot.image = images.robot3_walking1_left.convert_alpha()
                            else:
                                robot.image = images.robot3_walking2_left.convert_alpha()

                    if robot.name == 4:
                        if soldier_stats.locate[0] > robot.locate[0]:
                            if clock2 - animation18 > 0.4:
                                counter_7 += 1
                                animation18 = time.time()

                            if counter_7 % 2 == 1:
                                robot.image = images.robot4_walking1_right.convert_alpha()
                            else:
                                robot.image = images.robot4_walking2_right.convert_alpha()
                        if soldier_stats.locate[0] <= robot.locate[0]:
                            if clock2 - animation18 > 0.4:
                                counter_7 += 1
                                animation18 = time.time()

                            if counter_7 % 2 == 1:
                                robot.image = images.robot4_walking1_left.convert_alpha()
                            else:
                                robot.image = images.robot4_walking2_left.convert_alpha()

                else:
                    if robot.name == 1:
                        if clock2 - animation21 > robot.hit_speed:
                            fire_x = robot.locate[0] + 20
                            fire_y = robot.locate[1] + 20
                            dest_x = soldier_stats.locate[0]
                            dest_y = soldier_stats.locate[1]
                            animation21 = time.time()
                            attack_type = robot.name
                            robot_bullets1.append([attack_type, fire_x, fire_y, dest_x, dest_y])
                            sounds.play(sounds.laser_launched)
                        if soldier_stats.locate[0] > robot.locate[0]:
                            robot.image = images.robot1_attacking_right.convert_alpha()

                        if soldier_stats.locate[0] <= robot.locate[0]:
                            robot.image = images.robot1_attacking_left.convert_alpha()
                    if robot.name == 2:
                        if clock2 - animation22 > robot.hit_speed:
                            fire_x = robot.locate[0] + 20
                            fire_y = robot.locate[1] + 20
                            dest_x = soldier_stats.locate[0]
                            dest_y = soldier_stats.locate[1]
                            animation22 = time.time()
                            attack_type = robot.name
                            robot_bullets2.append([attack_type, fire_x, fire_y, dest_x, dest_y])
                            sounds.play(sounds.laser_launched)
                        if soldier_stats.locate[0] > robot.locate[0]:
                            robot.image = images.robot2_attacking_right.convert_alpha()

                        if soldier_stats.locate[0] <= robot.locate[0]:
                            robot.image = images.robot2_attacking_left.convert_alpha()
                    if robot.name == 3:
                        if clock2 - animation23 > robot.hit_speed:
                            fire_x = robot.locate[0] + 20
                            fire_y = robot.locate[1] + 20
                            dest_x = soldier_stats.locate[0]
                            dest_y = soldier_stats.locate[1]
                            animation23 = time.time()
                            attack_type = robot.name
                            robot_bullets3.append([attack_type, fire_x, fire_y, dest_x, dest_y])
                            sounds.play(sounds.laser_launched)
                        if soldier_stats.locate[0] > robot.locate[0]:
                            robot.image = images.robot3_attacking_right.convert_alpha()

                        if soldier_stats.locate[0] <= robot.locate[0]:
                            robot.image = images.robot3_attacking_left.convert_alpha()
                    if robot.name == 4:
                        if clock2 - animation24 > robot.hit_speed:
                            fire_x = robot.locate[0] + 20
                            fire_y = robot.locate[1] + 20
                            dest_x = soldier_stats.locate[0]
                            dest_y = soldier_stats.locate[1]
                            animation24 = time.time()
                            attack_type = robot.name
                            robot_bullets4.append([attack_type, fire_x, fire_y, dest_x, dest_y])
                            sounds.play(sounds.laser_launched)
                        if soldier_stats.locate[0] > robot.locate[0]:
                            if clock2 - animation18 > 0.4:
                                counter_7 += 1
                                animation18 = time.time()

                            if counter_7 % 2 == 1:
                                robot.image = images.robot4_attacking1_right.convert_alpha()
                            else:
                                robot.image = images.robot4_attacking2_right.convert_alpha()
                        if soldier_stats.locate[0] <= robot.locate[0]:
                            if clock2 - animation18 > 0.4:
                                counter_7 += 1
                                animation18 = time.time()
                            if counter_7 % 2 == 1:
                                robot.image = images.robot4_attacking1_left.convert_alpha()
                            else:
                                robot.image = images.robot4_attacking2_left.convert_alpha()

                screen.blit(robot.image, (robot.locate[0], robot.locate[1]))
            if robot_walk_count == 0:
                sounds.stop(sounds.heavy_robot_walk)
            robot_walk_count = 0

            for bullet in robot_bullets1:
                dx = bullet[3] - bullet[1]
                dy = bullet[4] - bullet[2]
                length1 = (dx ** 2 + dy ** 2) ** 0.5
                unit_dx = dx / length1
                unit_dy = dy / length1
                bullet[1] += unit_dx * 3
                bullet[2] += unit_dy * 3

                image3 = images.laser_1_1.convert_alpha()
                screen.blit(image3, (bullet[1], bullet[2]))

                if touch(image3, soldier_stats.image, bullet[1], bullet[2], soldier_stats.locate[0], soldier_stats.locate[1]):
                    if shield:
                        soldier_stats.hp -= 5
                    else:
                        soldier_stats.hp -= 10
                    index5 = robot_bullets1.index(bullet)
                    del robot_bullets1[index5]
                    continue

                if abs(bullet[1]-bullet[3]) < 5:
                    index5 = robot_bullets1.index(bullet)
                    del robot_bullets1[index5]
                    continue

            for bullet in robot_bullets2:
                dx = bullet[3] - bullet[1]
                dy = bullet[4] - bullet[2]
                length1 = (dx ** 2 + dy ** 2) ** 0.5
                unit_dx = dx / length1
                unit_dy = dy / length1
                bullet[1] += unit_dx * 3
                bullet[2] += unit_dy * 3

                image3 = images.laser_2_1.convert_alpha()
                screen.blit(image3, (bullet[1], bullet[2]))

                if touch(image3, soldier_stats.image, bullet[1], bullet[2], soldier_stats.locate[0], soldier_stats.locate[1]):
                    if shield:
                        soldier_stats.hp -= 5
                    else:
                        soldier_stats.hp -= 10
                    index5 = robot_bullets2.index(bullet)
                    del robot_bullets2[index5]
                    continue

                if abs(bullet[1]-bullet[3]) < 5:
                    index5 = robot_bullets2.index(bullet)
                    del robot_bullets2[index5]
                    continue

            for bullet in robot_bullets3:
                dx = bullet[3] - bullet[1]
                dy = bullet[4] - bullet[2]
                length1 = (dx ** 2 + dy ** 2) ** 0.5
                unit_dx = dx / length1
                unit_dy = dy / length1
                bullet[1] += unit_dx * 3
                bullet[2] += unit_dy * 3

                image3 = images.laser_3_1.convert_alpha()
                screen.blit(image3, (bullet[1], bullet[2]))

                if touch(image3, soldier_stats.image, bullet[1], bullet[2], soldier_stats.locate[0], soldier_stats.locate[1]):
                    if shield:
                        soldier_stats.hp -= 5
                    else:
                        soldier_stats.hp -= 10
                    index5 = robot_bullets3.index(bullet)
                    del robot_bullets3[index5]
                    continue

                if abs(bullet[1]-bullet[3]) < 5:
                    index5 = robot_bullets3.index(bullet)
                    del robot_bullets3[index5]
                    continue

            for bullet in robot_bullets4:
                dx = bullet[3] - bullet[1]
                dy = bullet[4] - bullet[2]
                length1 = (dx ** 2 + dy ** 2) ** 0.5
                unit_dx = dx / length1
                unit_dy = dy / length1
                bullet[1] += unit_dx * 3
                bullet[2] += unit_dy * 3

                image3 = images.fireball_1.convert_alpha()
                screen.blit(image3, (bullet[1], bullet[2]))

                if touch(image3, soldier_stats.image, bullet[1], bullet[2], soldier_stats.locate[0], soldier_stats.locate[1]):
                    if shield:
                        soldier_stats.hp -= 5
                    else:
                        soldier_stats.hp -= 10
                    index5 = robot_bullets4.index(bullet)
                    del robot_bullets4[index5]
                    continue

                if abs(bullet[1]-bullet[3]) < 5:
                    index5 = robot_bullets4.index(bullet)
                    del robot_bullets4[index5]
                    continue

            for powers in objects:
                screen.blit(powers.image, (powers.locate[0], powers.locate[1]))
                if touch(powers.image, soldier_stats.image, powers.locate[0], powers.locate[1], soldier_stats.locate[0], soldier_stats.locate[1]):
                    if powers.name == "heal":
                        sounds.play(sounds.heal_up)
                        soldier_stats.hp += powers.heal
                        if soldier_stats.hp > 100:
                            soldier_stats.hp = 100
                    if powers.name == "speed":
                        sounds.play(sounds.speed_boost)
                        speed = True
                        if soldier_stats.speed == 2:
                            soldier_stats.speed += powers.velocity
                        animation16 = time.time()
                    if powers.name == "shield":
                        sounds.play(sounds.shield_activated)
                        shield = True
                        animation17 = time.time()
                    if powers.name == "p90":
                        gun_stats = copy.copy(P90)
                    if powers.name == "m4a1":
                        gun_stats = copy.copy(M4A1)
                    if powers.name == "m249":
                        gun_stats = copy.copy(M249)
                    sounds.play(sounds.pickup)
                    index4 = objects.index(powers)
                    del objects[index4]

            if speed:
                screen.blit(images.speed_on_soldier, (soldier_stats.locate[0], soldier_stats.locate[1]))
            if shield:
                screen.blit(images.shield_on_soldier, (soldier_stats.locate[0]-7, soldier_stats.locate[1]))
            if clock2 - animation16 > 6 and speed:
                speed = False
                soldier_stats.speed = 2
            if clock2 - animation17 > 10 and shield:
                shield = False

            if soldier_stats.hp <= 0:
                pygame.mixer.stop()
                sounds.play(sounds.soldier_died)
                time.sleep(1)
                game = False
                options_menu = True
                game_options = False
                gap_avoid_timer = time.time()
                menu_music_timer = time.time() - 14
                robots = []
                wave_time = 15
                score = 0
                wave_count = 0
                soldier_stats.hp = 100


            def hedefi_kirp(baslangic_x, baslangic_y, hedef_x, hedef_y, maks_menzil):
                dx = hedef_x - baslangic_x
                dy = hedef_y - baslangic_y
                mesafe = math.hypot(dx, dy)

                if mesafe <= maks_menzil:
                    return hedef_x, hedef_y
                else:
                    oran = maks_menzil / mesafe
                    yeni_x = baslangic_x + dx * oran
                    yeni_y = baslangic_y + dy * oran
                    return [yeni_x, yeni_y]

            if mouse_press[0]:
                if gun_stats.ammo > 0:
                    if clock2 - animation14 > gun_stats.hit_speed:
                        animation14 = time.time()
                        gun_stats.ammo -= 1
                        if mouse_x >= soldier_stats.locate[0] + 20:
                            new_x = soldier_stats.locate[0] + 70
                            new_y = soldier_stats.locate[1] + 35
                        if mouse_x < soldier_stats.locate[0] + 20:
                            new_x = soldier_stats.locate[0]
                            new_y = soldier_stats.locate[1] + 27
                        mouse_x2 = hedefi_kirp(new_x, new_y, mouse_x, mouse_y, gun_stats.reach)[0]
                        mouse_y2 = hedefi_kirp(new_x, new_y, mouse_x, mouse_y, gun_stats.reach)[1]
                        bullets.append([copy.copy(gun_stats), mouse_x2, mouse_y2, new_x, new_y])
                if clock2 - animation9 > 1.3 and gun_stats.ammo > 0:
                    sounds.play(sounds.machine_gun)
                    animation9 = time.time()
                if clock2 - animation10 > 0.1:
                    counter_6 += 1
                    animation10 = time.time()
                if counter_6 % 2 == 1:
                    if mouse_x < soldier_stats.locate[0] + 20:
                        last_direction = "left"
                        if key[pygame.K_a] or key[pygame.K_s] or key[pygame.K_d] or key[pygame.K_w]:
                            soldier_stats.image = images.soldier_running_attacking_left1.convert_alpha()
                        else:
                            soldier_stats.image = images.soldier_attacking_left1.convert_alpha()
                    if mouse_x >= soldier_stats.locate[0] + 20:
                        last_direction = "right"
                        if key[pygame.K_a] or key[pygame.K_s] or key[pygame.K_d] or key[pygame.K_w]:
                            soldier_stats.image = images.soldier_running_attacking_right1.convert_alpha()
                        else:
                            soldier_stats.image = images.soldier_attacking_right1.convert_alpha()
                    if counter_6 == 9:
                        counter_6 = 0

                if counter_6 % 2 == 0:
                    if mouse_x < soldier_stats.locate[0] + 20:
                        if key[pygame.K_a] or key[pygame.K_s] or key[pygame.K_d] or key[pygame.K_w]:
                            soldier_stats.image = images.soldier_running_attacking_left2.convert_alpha()
                        else:
                            soldier_stats.image = images.soldier_attacking_left2.convert_alpha()
                    if mouse_x >= soldier_stats.locate[0] + 20:
                        if key[pygame.K_a] or key[pygame.K_s] or key[pygame.K_d] or key[pygame.K_w]:
                            soldier_stats.image = images.soldier_running_attacking_right2.convert_alpha()
                        else:
                            soldier_stats.image = images.soldier_attacking_right2.convert_alpha()

            else:
                sounds.stop(sounds.machine_gun)
                animation9 = time.time() - 2

            if len(bullets) > 0:
                for bullet in bullets:
                    dx = bullet[1] - bullet[3]
                    dy = bullet[2] - bullet[4]
                    length1 = (dx**2 + dy**2) ** 0.5

                    unit_dx = dx / length1
                    unit_dy = dy / length1
                    bullet[3] += unit_dx * bullet[0].projectile_speed
                    bullet[4] += unit_dy * bullet[0].projectile_speed

                    if bullet[0].name != "m249":
                        if abs(bullet[3] - bullet[1]) < 5:
                            index2 = bullets.index(bullet)
                            del bullets[index2]
                    else:
                        if abs(bullet[3] - bullet[1]) < 8:
                            index2 = bullets.index(bullet)
                            del bullets[index2]

            if len(bullets) > 0:
                for bullet in bullets:
                    if bullet[0].name == "m4a1":
                        image_bullet = images.bullet_M4A1.convert_alpha()
                    elif bullet[0].name == "m249":
                        image_bullet = images.bullet_M249.convert_alpha()
                    elif bullet[0].name == "p90":
                        image_bullet = images.bullet_P90.convert_alpha()
                    else:
                        image_bullet = None
                    screen.blit(image_bullet, (bullet[3], bullet[4]))
                    for robot in robots:
                        robot_image = robot.image.convert_alpha()
                        hit1 = touch(image_bullet, robot_image, bullet[3], bullet[4], robot.locate[0], robot.locate[1])
                        if hit1:
                            sounds.play(sounds.bullet_hit_robot)
                            if bullet[0].name == "m4a1":
                                robot.hp -= M4A1.damage
                            if bullet[0].name == "p90":
                                robot.hp -= P90.damage
                            if bullet[0].name == "m249":
                                robot.hp -= M249.damage
                            index3 = bullets.index(bullet)
                            del bullets[index3]
                            break

            if gun_stats.ammo <= 0:
                if once2:
                    sounds.play(sounds.reload)
                    sounds.stop(sounds.machine_gun)
                    once2 = False
                if clock2 - animation15 > gun_stats.reload:
                    if gun_stats.name == "m4a1":
                        gun_stats.ammo = M4A1.ammo
                    if gun_stats.name == "p90":
                        gun_stats.ammo = P90.ammo
                    if gun_stats.name == "m249":
                        gun_stats.ammo = M249.ammo
            else:
                once2 = True
                animation15 = time.time()



            if (((key[pygame.K_a] and key[pygame.K_d]) and (not key[pygame.K_w] and not key[pygame.K_s])) or
               ((key[pygame.K_w] and key[pygame.K_s]) and (not key[pygame.K_a] and not key[pygame.K_d]))):
                sounds.stop(sounds.soldier_walking)
                animation6 = time.time() - 4

            if key[pygame.K_LSHIFT] and not (key[pygame.K_a] or key[pygame.K_w] or key[pygame.K_s] or key[pygame.K_d]):
                sounds.stop(sounds.soldier_walking)
                animation6 = time.time() - 4

            soldier_rect = soldier_stats.image.get_rect(topleft=(soldier_stats.locate[0], soldier_stats.locate[1]))
            screen.blit(soldier_stats.image, soldier_rect)

            if clock2 - fog_timer > 3:
                fog_locate_left = random.randint(0, 680)
                fog_width_left = random.randint(150, 300)
                fog_height_left = random.randint(45, 65)
                add_left_fog = pygame.Surface((fog_width_left, fog_height_left), pygame.SRCALPHA)
                add_left_fog.fill((fog_r, fog_g, fog_b, fog_alpha))
                fog_effect_left.append(add_left_fog)
                fog_locates_left.append([-300, fog_locate_left])

                fog_locate_right = random.randint(0, 680)
                fog_width_right = random.randint(150, 300)
                fog_height_right = random.randint(45, 65)
                add_right_fog = pygame.Surface((fog_width_right, fog_height_right), pygame.SRCALPHA)
                add_right_fog.fill((fog_r, fog_g, fog_b, fog_alpha))
                fog_effect_right.append(add_right_fog)
                fog_locates_right.append([800, fog_locate_right])

                fog_timer = time.time()

            if len(fog_effect_left) > 1:
                fog_index1 = 0
                for fogs in fog_effect_left:
                    screen.blit(fogs, (fog_locates_left[fog_index1][0], fog_locates_left[fog_index1][1]))
                    fog_locates_left[fog_index1][0] += 1
                    if fog_locates_left[fog_index1][0] >= 800:
                        del fog_locates_left[fog_index1]
                        del fog_effect_left[fog_index1]
                    fog_index1 += 1

            if len(fog_effect_right) > 1:
                fog_index2 = 0
                for fogs in fog_effect_right:
                    screen.blit(fogs, (fog_locates_right[fog_index2][0], fog_locates_right[fog_index2][1]))
                    fog_locates_right[fog_index2][0] -= 1
                    if fog_locates_right[fog_index2][0] <= -300:
                        del fog_locates_right[fog_index2]
                        del fog_effect_right[fog_index2]
                    fog_index2 += 1

        if key[pygame.K_ESCAPE]:
            pygame.mixer.stop()
            game = False
            options_menu = True
            gap_avoid_timer = time.time()
            menu_music_timer = time.time() - 14
            time_gap = True

        pygame.time.Clock().tick(fps)
        pygame.display.flip()

    pygame.time.Clock().tick(fps)
    pygame.display.flip()
