import pygame
import os

SPRITE_SIZE  = 96
DISPLAY_SIZE = 128

HITBOX_W = 44
HITBOX_H = 48

# Персонаж в 128px кадре заканчивается на 108px от верха (отступ снизу 20px)
SPRITE_BOTTOM_OFFSET = 108


def load_spritesheet(path, frame_w, display_size):
    sheet  = pygame.image.load(path).convert_alpha()
    frames = []
    n      = sheet.get_width() // frame_w
    for i in range(n):
        frame = sheet.subsurface((i * frame_w, 0, frame_w, sheet.get_height()))
        frame = pygame.transform.scale(frame, (display_size, display_size))
        frames.append(frame)
    return frames


class Player:
    def __init__(self, sprite_dir="sprites"):
        self.rect  = pygame.Rect(100, 400, HITBOX_W, HITBOX_H)
        self.vel_x = 0.0
        self.vel_y = 0.0
        self.on_ground    = False
        self.facing_right = True
        self.attacking    = False
        self.attack_timer = 0
        self.attack_duration = 500

        self.gravity      = 0.55
        self.jump_force   = -14
        self.max_speed    = 9
        self.acceleration = 0.7
        self.friction     = 0.82

        def sp(name):
            return os.path.join(sprite_dir, name)

        self.animations = {
            "idle":   load_spritesheet(sp("IDLE.png"),     SPRITE_SIZE, DISPLAY_SIZE),
            "run":    load_spritesheet(sp("RUN.png"),      SPRITE_SIZE, DISPLAY_SIZE),
            "hurt":   load_spritesheet(sp("HURT.png"),     SPRITE_SIZE, DISPLAY_SIZE),
            "attack": load_spritesheet(sp("ATTACK 1.png"), SPRITE_SIZE, DISPLAY_SIZE),
        }

        self.anim       = "idle"
        self.frame_idx  = 0
        self._last_t    = 0
        self.anim_speed = {"idle": 120, "run": 70, "hurt": 100, "attack": 80}

    def _set_anim(self, name):
        if self.anim != name:
            self.anim      = name
            self.frame_idx = 0

    def _advance_frame(self, now):
        spd = self.anim_speed[self.anim]
        if now - self._last_t > spd:
            self.frame_idx = (self.frame_idx + 1) % len(self.animations[self.anim])
            self._last_t   = now

    def update(self, keys, platforms):
        now    = pygame.time.get_ticks()
        moving = False

        if self.attacking:
            self._set_anim("attack")
            if now - self.attack_timer > self.attack_duration:
                self.attacking = False
        else:
            if keys[pygame.K_z] or keys[pygame.K_x]:
                self.attacking    = True
                self.attack_timer = now
                self.frame_idx    = 0

            if keys[pygame.K_LEFT]:
                self.vel_x -= self.acceleration
                self.facing_right = False
                moving = True
            if keys[pygame.K_RIGHT]:
                self.vel_x += self.acceleration
                self.facing_right = True
                moving = True

            self._set_anim("run" if abs(self.vel_x) > 0.4 else "idle")

        if not moving:
            self.vel_x *= self.friction
            if abs(self.vel_x) < 0.2:
                self.vel_x = 0.0

        self.vel_x = max(-self.max_speed, min(self.max_speed, self.vel_x))

        if keys[pygame.K_SPACE] and self.on_ground:
            self.vel_y     = self.jump_force
            self.on_ground = False

        self.vel_y  += self.gravity
        self.rect.x += int(self.vel_x)
        self.rect.y += int(self.vel_y)

        self.on_ground = False
        for plat in platforms:
            if self.rect.colliderect(plat) and self.vel_y >= 0:
                self.rect.bottom = plat.top
                self.vel_y       = 0.0
                self.on_ground   = True

        self._advance_frame(now)

    def draw(self, screen, camera_x):
        frame = self.animations[self.anim][self.frame_idx]
        if not self.facing_right:
            frame = pygame.transform.flip(frame, True, False)

        draw_x = self.rect.centerx - camera_x - DISPLAY_SIZE // 2
        draw_y = self.rect.bottom  - SPRITE_BOTTOM_OFFSET
        screen.blit(frame, (draw_x, draw_y))

        # debug хитбокс:
        # pygame.draw.rect(screen, (255,0,0), self.rect.move(-camera_x, 0), 2)