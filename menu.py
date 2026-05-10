import pygame

class Menu:
    def __init__(self, screen):
        self.screen       = screen
        self.font_big     = pygame.font.SysFont("Arial", 64, bold=True)
        self.font_small   = pygame.font.SysFont("Arial", 36)
        self.main_options = ["Новая игра", "Продолжить", "Выход"]
        self.selected     = 0
        self.state        = "main"
        self.level_count  = 2

    def draw(self):
        self.screen.fill((10, 10, 30))
        W = self.screen.get_width()
        title = self.font_big.render("SAMURAI ADVENTURE", True, (255, 200, 60))
        self.screen.blit(title, (W // 2 - title.get_width() // 2, 80))

        if self.state == "main":
            for i, opt in enumerate(self.main_options):
                color = (255, 220, 60) if i == self.selected else (200, 200, 200)
                txt   = self.font_small.render(opt, True, color)
                self.screen.blit(txt, (W // 2 - txt.get_width() // 2, 260 + i * 70))
        elif self.state == "level_select":
            hint = self.font_small.render("Выбери уровень:", True, (200, 200, 200))
            self.screen.blit(hint, (W // 2 - hint.get_width() // 2, 220))
            for i in range(self.level_count):
                color = (255, 220, 60) if i == self.selected else (200, 200, 200)
                txt   = self.font_small.render(f"Уровень {i + 1}", True, color)
                self.screen.blit(txt, (W // 2 - txt.get_width() // 2, 300 + i * 70))
            back = self.font_small.render("ESC — назад", True, (150, 150, 150))
            self.screen.blit(back, (W // 2 - back.get_width() // 2, 500))

    def handle_input(self, event):
        if event.type == pygame.KEYDOWN:
            if self.state == "main":
                if event.key == pygame.K_UP:
                    self.selected = (self.selected - 1) % len(self.main_options)
                if event.key == pygame.K_DOWN:
                    self.selected = (self.selected + 1) % len(self.main_options)
                if event.key == pygame.K_RETURN:
                    opt = self.main_options[self.selected]
                    if opt == "Новая игра":
                        self.state    = "level_select"
                        self.selected = 0
                    elif opt == "Продолжить":
                        return "continue"
                    elif opt == "Выход":
                        return "quit"
            elif self.state == "level_select":
                if event.key == pygame.K_UP:
                    self.selected = (self.selected - 1) % self.level_count
                if event.key == pygame.K_DOWN:
                    self.selected = (self.selected + 1) % self.level_count
                if event.key == pygame.K_RETURN:
                    lvl = self.selected + 1
                    self.state    = "main"
                    self.selected = 0
                    return f"level_{lvl}"
                if event.key == pygame.K_ESCAPE:
                    self.state    = "main"
                    self.selected = 0
        return None