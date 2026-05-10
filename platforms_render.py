import pygame

# 1. Исправленная загрузка
tileset = pygame.image.load("kenney_pixel_platformer/Tilemap/tiles_packed.png").convert_alpha()


def get_tile(x_idx, y_idx, size=18):
    rect = pygame.Rect(x_idx * size, y_idx * size, size, size)
    image = tileset.subsurface(rect)
    # Масштабируем до 40x40 (или подбери размер под свой уровень)
    return pygame.transform.scale(image, (40, 40))


# 2. Выбираем конкретные тайлы (индексы для сета Kenney)
TILE_TOP = get_tile(0, 0)  # Трава (верх)
TILE_CENTER = get_tile(0, 1)  # Земля (внутренность)


def draw_platforms(screen, platforms, camera_x, decorations):
    # Сначала рисуем декорации (кусты/камни), чтобы они были ЗА платформой
    # (или ПОСЛЕ платформ, если это трава ПОВЕРХ земли)

    for plat in platforms:
        for x in range(0, plat.width, 40):
            for y in range(0, plat.height, 40):
                # Если это самый верхний слой платформы — рисуем траву
                if y == 0:
                    img = TILE_TOP
                else:
                    img = TILE_CENTER

                screen.blit(img, (plat.x + x - camera_x, plat.y + y))


def build_decorations(platforms):
    """Здесь можно логически расставить траву и камни из Kenney"""
    # Пока возвращаем пустой список или логику для мелких объектов
    return []
