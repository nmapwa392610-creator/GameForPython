import pygame
import sys
from character import Player
from menu import Menu
from levels import LEVELS
from background import Background
from platforms_render import draw_platforms, build_decorations

# ── настройки ────────────────────────────────────────────────────
WIDTH, HEIGHT = 900, 560
FPS           = 60
SPRITE_DIR    = "sprites"

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Samurai Adventure")
clock  = pygame.time.Clock()

# ── шрифты ───────────────────────────────────────────────────────
font_big   = pygame.font.SysFont("Arial", 52, bold=True)
font_small = pygame.font.SysFont("Arial", 28)

# ── состояние ────────────────────────────────────────────────────
state         = "menu"
current_level = 1
level_complete= False

menu       = Menu(screen)
player     = Player(SPRITE_DIR)
bg         = Background(WIDTH, HEIGHT)
platforms  = LEVELS[current_level]["platforms"]
finish     = LEVELS[current_level]["finish"]
decorations= build_decorations(platforms)


def reset_game(level):
    global player, platforms, finish, current_level, level_complete, decorations, bg
    current_level  = level
    player         = Player(SPRITE_DIR)
    platforms      = LEVELS[level]["platforms"]
    finish         = LEVELS[level]["finish"]
    decorations    = build_decorations(platforms)
    bg             = Background(WIDTH, HEIGHT)
    level_complete = False


def draw_finish(cam_x):
    r = finish.move(-cam_x, 0)
    # анимированный столб
    t = pygame.time.get_ticks() / 500
    import math
    glow = int(180 + 60 * math.sin(t))
    pygame.draw.rect(screen, (255, glow, 30), r)
    pygame.draw.rect(screen, (255, 255, 100), r, 3)
    txt = font_small.render("FINISH", True, (0, 0, 0))
    screen.blit(txt, (r.x + r.width // 2 - txt.get_width() // 2, r.y + 10))


def draw_hud():
    lvl_txt = font_small.render(f"Уровень {current_level}", True, (255, 255, 255))
    screen.blit(lvl_txt, (16, 12))
    ctrl    = font_small.render("← → движение   ПРОБЕЛ прыжок   ESC меню", True, (200, 220, 255))
    screen.blit(ctrl, (WIDTH // 2 - ctrl.get_width() // 2, HEIGHT - 32))


def draw_level_complete():
    overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 120))
    screen.blit(overlay, (0, 0))
    msg  = font_big.render("УРОВЕНЬ ПРОЙДЕН!", True, (255, 230, 60))
    hint = font_small.render("Нажми ENTER — следующий уровень", True, (220, 255, 220))
    screen.blit(msg,  (WIDTH // 2 - msg.get_width()  // 2, HEIGHT // 2 - 50))
    screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, HEIGHT // 2 + 20))


# ── главный цикл ─────────────────────────────────────────────────
while True:
    dt     = clock.tick(FPS)
    events = pygame.event.get()

    for event in events:
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # ══ МЕНЮ ══════════════════════════════════════════════════════
    if state == "menu":
        for event in events:
            result = menu.handle_input(event)
            if result and result.startswith("level_"):
                reset_game(int(result.split("_")[1]))
                state = "game"
            elif result == "continue":
                state = "game"
            elif result == "quit":
                pygame.quit()
                sys.exit()
        menu.draw()

    # ══ ИГРА ══════════════════════════════════════════════════════
    elif state == "game":
        keys = pygame.key.get_pressed()

        if keys[pygame.K_ESCAPE]:
            state = "menu"

        if not level_complete:
            player.update(keys, platforms)
            if player.rect.colliderect(finish):
                level_complete = True

        # переход на следующий уровень
        if level_complete:
            for event in events:
                if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                    nxt = current_level + 1
                    if nxt in LEVELS:
                        reset_game(nxt)
                    else:
                        state = "menu"

        camera_x = player.rect.x - WIDTH // 3
        bg.update(camera_x)

        # ── рисуем ────────────────────────────────────────────────
        bg.draw(screen, camera_x)
        draw_platforms(screen, platforms, camera_x, decorations)
        draw_finish(camera_x)
        player.draw(screen, camera_x)
        draw_hud()

        if level_complete:
            draw_level_complete()

    pygame.display.flip()