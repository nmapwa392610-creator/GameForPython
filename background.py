class Background:
    def __init__(self, width, height):
        # Загружаем твой скачанный фон
        self.image = pygame.image.load("path/to/your_background.png").convert()
        self.image = pygame.transform.scale(self.image, (width, height))
        self.width = width

    def update(self, camera_x):
        # Рассчитываем смещение для параллакса (0.5 - скорость)
        self.rel_x = -(camera_x * 0.5) % self.width

    def draw(self, screen, camera_x):
        # Рисуем две копии, чтобы фон был бесконечным
        screen.blit(self.image, (self.rel_x - self.width, 0))
        screen.blit(self.image, (self.rel_x, 0))
