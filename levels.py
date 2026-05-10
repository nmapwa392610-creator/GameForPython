import pygame

LEVELS = {
    1: {
        "platforms": [
            pygame.Rect(0,   500, 3000, 60),
            pygame.Rect(300, 380, 160,  22),
            pygame.Rect(550, 300, 140,  22),
            pygame.Rect(780, 230, 160,  22),
            pygame.Rect(1020,330, 200,  22),
            pygame.Rect(1280,260, 150,  22),
            pygame.Rect(1550,380, 200,  22),
            pygame.Rect(1820,300, 160,  22),
            pygame.Rect(2100,200, 180,  22),
            pygame.Rect(2380,350, 200,  22),
            pygame.Rect(2650,260, 160,  22),
        ],
        "finish": pygame.Rect(2850, 400, 55, 100),
    },
    2: {
        "platforms": [
            pygame.Rect(0,   500, 4000, 60),
            pygame.Rect(200, 380, 120,  22),
            pygame.Rect(420, 290, 110,  22),
            pygame.Rect(620, 200, 110,  22),
            pygame.Rect(820, 300, 180,  22),
            pygame.Rect(1100,400, 110,  22),
            pygame.Rect(1350,260, 150,  22),
            pygame.Rect(1650,360, 200,  22),
            pygame.Rect(1950,210, 110,  22),
            pygame.Rect(2250,310, 200,  22),
            pygame.Rect(2550,460, 160,  22),
            pygame.Rect(2820,310, 180,  22),
            pygame.Rect(3100,200, 160,  22),
            pygame.Rect(3400,360, 200,  22),
        ],
        "finish": pygame.Rect(3800, 400, 55, 100),
    },
}