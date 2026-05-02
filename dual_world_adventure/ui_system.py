import pygame
from config import *
import math

class UISystem:
    def __init__(self, screen):
        self.screen = screen
        self.font_large = None
        self.font_medium = None
        self.font_small = None
        self.font_tiny = None
        self.animation_time = 0
        self.particles = []
        
    def load_fonts(self):
        try:
            self.font_large = pygame.font.Font(None, 80)
            self.font_medium = pygame.font.Font(None, 52)
            self.font_small = pygame.font.Font(None, 38)
            self.font_tiny = pygame.font.Font(None, 28)
        except:
            self.font_large = pygame.font.SysFont('arial', 80)
            self.font_medium = pygame.font.SysFont('arial', 52)
            self.font_small = pygame.font.SysFont('arial', 38)
            self.font_tiny = pygame.font.SysFont('arial', 28)
    
    def draw_gradient_background(self, top_color, bottom_color):
        for y in range(SCREEN_HEIGHT):
            ratio = y / SCREEN_HEIGHT
            r = int(top_color[0] + (bottom_color[0] - top_color[0]) * ratio)
            g = int(top_color[1] + (bottom_color[1] - top_color[1]) * ratio)
            b = int(top_color[2] + (bottom_color[2] - top_color[2]) * ratio)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (SCREEN_WIDTH, y))
    
    def draw_rounded_rect(self, x, y, width, height, color, radius=20, border_width=0, border_color=None):
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        pygame.draw.rect(surface, color, (radius, 0, width - 2 * radius, height))
        pygame.draw.rect(surface, color, (0, radius, width, height - 2 * radius))
        pygame.draw.circle(surface, color, (radius, radius), radius)
        pygame.draw.circle(surface, color, (width - radius, radius), radius)
        pygame.draw.circle(surface, color, (radius, height - radius), radius)
        pygame.draw.circle(surface, color, (width - radius, height - radius), radius)
        
        if border_width > 0 and border_color:
            pygame.draw.rect(surface, border_color, (radius, 0, width - 2 * radius, border_width))
            pygame.draw.rect(surface, border_color, (radius, height - border_width, width - 2 * radius, border_width))
            pygame.draw.rect(surface, border_color, (0, radius, border_width, height - 2 * radius))
            pygame.draw.rect(surface, border_color, (width - border_width, radius, border_width, height - 2 * radius))
            
        self.screen.blit(surface, (x, y))
        
    def draw_text_with_outline(self, text, font, text_color, outline_color, x, y, center=True, outline_width=2):
        for dx in range(-outline_width, outline_width + 1):
            for dy in range(-outline_width, outline_width + 1):
                if dx != 0 or dy != 0:
                    text_surface = font.render(text, True, outline_color)
                    text_rect = text_surface.get_rect()
                    if center:
                        text_rect.center = (x + dx, y + dy)
                    else:
                        text_rect.topleft = (x + dx, y + dy)
                    self.screen.blit(text_surface, text_rect)
        
        text_surface = font.render(text, True, text_color)
        text_rect = text_surface.get_rect()
        if center:
            text_rect.center = (x, y)
        else:
            text_rect.topleft = (x, y)
        self.screen.blit(text_surface, text_rect)
        
    def draw_glowing_text(self, text, font, base_color, glow_color, x, y, center=True, glow_intensity=10):
        glow_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        for i in range(glow_intensity, 0, -2):
            alpha = int(50 * (1 - i / glow_intensity))
            temp_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            text_surface = font.render(text, True, glow_color + (alpha,))
            text_rect = text_surface.get_rect()
            if center:
                text_rect.center = (x, y)
            else:
                text_rect.topleft = (x, y)
            temp_surface.blit(text_surface, text_rect)
            scaled = pygame.transform.smoothscale(temp_surface, 
                (int(SCREEN_WIDTH * (1 + i * 0.005)), int(SCREEN_HEIGHT * (1 + i * 0.005))))
            offset_x = (scaled.get_width() - SCREEN_WIDTH) // 2
            offset_y = (scaled.get_height() - SCREEN_HEIGHT) // 2
            glow_surface.blit(scaled, (-offset_x, -offset_y))
        
        self.screen.blit(glow_surface, (0, 0))
        
        text_surface = font.render(text, True, base_color)
        text_rect = text_surface.get_rect()
        if center:
            text_rect.center = (x, y)
        else:
            text_rect.topleft = (x, y)
        self.screen.blit(text_surface, text_rect)
        
    def update_particles(self):
        self.animation_time += 1
        
    def draw_decorative_particles(self, count=20):
        for i in range(count):
            angle = (self.animation_time * 0.02 + i * 0.5) % (math.pi * 2)
            radius = 100 + math.sin(self.animation_time * 0.03 + i) * 50
            x = SCREEN_WIDTH // 2 + int(math.cos(angle) * radius)
            y = SCREEN_HEIGHT // 2 + int(math.sin(angle) * radius * 0.5)
            size = 3 + int(math.sin(self.animation_time * 0.05 + i) * 2)
            alpha = 100 + int(math.sin(self.animation_time * 0.04 + i * 0.3) * 50)
            
            particle_surface = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(particle_surface, (180, 180, 255, alpha), (size, size), size)
            self.screen.blit(particle_surface, (x - size, y - size))
            
    def draw_main_menu(self):
        self.update_particles()
        
        self.draw_gradient_background((10, 10, 40), (30, 0, 60))
        self.draw_decorative_particles(30)
        
        for i in range(5):
            pulse = 0.8 + 0.2 * math.sin(self.animation_time * 0.05 + i * 0.5)
            radius = int(150 + i * 80)
            alpha = int(30 * pulse)
            
            circle_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            pygame.draw.circle(circle_surface, (150, 100, 200, alpha), 
                             (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3), radius)
            self.screen.blit(circle_surface, (0, 0))
        
        title_y = SCREEN_HEIGHT // 4
        subtitle_y = title_y + 80
        
        self.draw_glowing_text("DUAL WORLD", self.font_large, 
                               (220, 200, 255), (180, 120, 255),
                               SCREEN_WIDTH // 2, title_y, glow_intensity=8)
        
        self.draw_glowing_text("ADVENTURE", self.font_medium,
                               (255, 180, 100), (255, 100, 50),
                               SCREEN_WIDTH // 2, subtitle_y, glow_intensity=6)
        
        button_y = SCREEN_HEIGHT // 2 + 30
        button_width = 350
        button_height = 70
        button_x = SCREEN_WIDTH // 2 - button_width // 2
        
        pulse = 0.9 + 0.1 * math.sin(self.animation_time * 0.08)
        button_alpha = int(200 * pulse)
        
        self.draw_rounded_rect(button_x, button_y, button_width, button_height,
                               (50, 30, 100, button_alpha), radius=15,
                               border_width=3, border_color=(150, 100, 255))
        
        self.draw_text_with_outline("Press ENTER to Start", self.font_medium,
                                    (255, 255, 255), (100, 50, 150),
                                    SCREEN_WIDTH // 2, button_y + button_height // 2)
        
        controls_y = SCREEN_HEIGHT - 200
        self.draw_rounded_rect(SCREEN_WIDTH // 2 - 200, controls_y, 400, 180,
                               (20, 20, 50, 180), radius=10)
        
        self.draw_text_with_outline("Controls", self.font_small,
                                    (200, 150, 255), (50, 20, 100),
                                    SCREEN_WIDTH // 2, controls_y + 25)
        
        controls = [
            ("A/D or Arrow Keys", "Move"),
            ("W/Up/Space", "Jump"),
            ("SHIFT", "Switch Worlds"),
            ("ESC", "Pause")
        ]
        
        for i, (key, action) in enumerate(controls):
            line_y = controls_y + 60 + i * 30
            self.draw_text_with_outline(f"{key}  -  {action}", self.font_tiny,
                                        (180, 180, 200), (20, 20, 50),
                                        SCREEN_WIDTH // 2, line_y)
        
    def draw_pause_menu(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.screen.blit(overlay, (0, 0))
        
        self.update_particles()
        
        box_width = 400
        box_height = 300
        box_x = SCREEN_WIDTH // 2 - box_width // 2
        box_y = SCREEN_HEIGHT // 2 - box_height // 2
        
        self.draw_rounded_rect(box_x, box_y, box_width, box_height,
                               (30, 20, 60, 230), radius=20,
                               border_width=4, border_color=(100, 80, 150))
        
        self.draw_glowing_text("PAUSED", self.font_large,
                               (255, 200, 100), (255, 100, 50),
                               SCREEN_WIDTH // 2, box_y + 70, glow_intensity=5)
        
        button_y1 = box_y + 160
        button_y2 = box_y + 240
        button_width = 280
        button_height = 50
        
        self.draw_rounded_rect(SCREEN_WIDTH // 2 - button_width // 2, button_y1,
                               button_width, button_height,
                               (60, 40, 100, 200), radius=12,
                               border_width=2, border_color=(120, 80, 180))
        self.draw_text_with_outline("Press ESC to Resume", self.font_small,
                                    (220, 220, 255), (50, 30, 80),
                                    SCREEN_WIDTH // 2, button_y1 + button_height // 2)
        
        self.draw_rounded_rect(SCREEN_WIDTH // 2 - button_width // 2, button_y2,
                               button_width, button_height,
                               (80, 30, 30, 200), radius=12,
                               border_width=2, border_color=(180, 80, 80))
        self.draw_text_with_outline("Press Q to Quit", self.font_small,
                                    (255, 200, 200), (80, 30, 30),
                                    SCREEN_WIDTH // 2, button_y2 + button_height // 2)
        
    def draw_level_complete(self, level_name, level_number, time_elapsed, deaths):
        self.update_particles()
        
        self.draw_gradient_background((0, 30, 60), (0, 50, 100))
        self.draw_decorative_particles(25)
        
        for i in range(3):
            pulse = 0.7 + 0.3 * math.sin(self.animation_time * 0.06 + i * 1.0)
            radius = int(100 + i * 120)
            alpha = int(40 * pulse)
            
            circle_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            pygame.draw.circle(circle_surface, (100, 200, 150, alpha), 
                             (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3), radius)
            self.screen.blit(circle_surface, (0, 0))
        
        title_y = SCREEN_HEIGHT // 5
        self.draw_glowing_text("LEVEL COMPLETE!", self.font_large,
                               (100, 255, 150), (50, 200, 100),
                               SCREEN_WIDTH // 2, title_y, glow_intensity=10)
        
        box_width = 450
        box_height = 280
        box_x = SCREEN_WIDTH // 2 - box_width // 2
        box_y = title_y + 100
        
        self.draw_rounded_rect(box_x, box_y, box_width, box_height,
                               (10, 40, 60, 200), radius=15,
                               border_width=3, border_color=(100, 180, 150))
        
        self.draw_text_with_outline(f"Level {level_number}: {level_name}", self.font_medium,
                                    (200, 255, 220), (20, 60, 40),
                                    SCREEN_WIDTH // 2, box_y + 50)
        
        minutes = int(time_elapsed // 60)
        seconds = int(time_elapsed % 60)
        time_str = f"Time: {minutes:02d}:{seconds:02d}"
        
        self.draw_text_with_outline(time_str, self.font_medium,
                                    (255, 255, 150), (80, 80, 20),
                                    SCREEN_WIDTH // 2, box_y + 110)
        
        deaths_text = f"Deaths: {deaths}"
        deaths_color = (255, 100, 100) if deaths > 0 else (150, 255, 150)
        self.draw_text_with_outline(deaths_text, self.font_medium,
                                    deaths_color, (80, 20, 20),
                                    SCREEN_WIDTH // 2, box_y + 170)
        
        if deaths == 0:
            self.draw_glowing_text("PERFECT RUN!", self.font_small,
                                   (255, 215, 0), (255, 150, 0),
                                   SCREEN_WIDTH // 2, box_y + 220, glow_intensity=4)
        
        button_y = box_y + box_height + 50
        button_width = 350
        button_height = 60
        
        pulse = 0.9 + 0.1 * math.sin(self.animation_time * 0.08)
        self.draw_rounded_rect(SCREEN_WIDTH // 2 - button_width // 2, button_y,
                               button_width, button_height,
                               (50, 100, 80, int(200 * pulse)), radius=12,
                               border_width=3, border_color=(100, 200, 150))
        
        self.draw_text_with_outline("Press ENTER for Next Level", self.font_small,
                                    (220, 255, 240), (30, 80, 60),
                                    SCREEN_WIDTH // 2, button_y + button_height // 2)
        
    def draw_game_over(self, deaths):
        self.update_particles()
        
        self.draw_gradient_background((60, 0, 0), (100, 20, 20))
        
        for i in range(5):
            pulse = 0.6 + 0.4 * math.sin(self.animation_time * 0.04 + i * 0.8)
            alpha = int(50 * pulse)
            
            line_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            y = int(SCREEN_HEIGHT * (0.2 + i * 0.15))
            pygame.draw.line(line_surface, (200, 50, 50, alpha), 
                           (0, y), (SCREEN_WIDTH, y), 3)
            self.screen.blit(line_surface, (0, 0))
        
        title_y = SCREEN_HEIGHT // 4
        self.draw_glowing_text("GAME OVER", self.font_large,
                               (255, 80, 80), (200, 0, 0),
                               SCREEN_WIDTH // 2, title_y, glow_intensity=12)
        
        box_width = 400
        box_height = 180
        box_x = SCREEN_WIDTH // 2 - box_width // 2
        box_y = title_y + 120
        
        self.draw_rounded_rect(box_x, box_y, box_width, box_height,
                               (60, 10, 10, 200), radius=15,
                               border_width=3, border_color=(180, 60, 60))
        
        self.draw_text_with_outline(f"Total Deaths: {deaths}", self.font_medium,
                                    (255, 180, 180), (80, 20, 20),
                                    SCREEN_WIDTH // 2, box_y + 60)
        
        button_y1 = box_y + box_height + 40
        button_y2 = button_y1 + 80
        button_width = 280
        button_height = 55
        
        self.draw_rounded_rect(SCREEN_WIDTH // 2 - button_width // 2, button_y1,
                               button_width, button_height,
                               (60, 80, 50, 200), radius=12,
                               border_width=2, border_color=(120, 180, 100))
        self.draw_text_with_outline("Press ENTER to Retry", self.font_small,
                                    (220, 255, 200), (40, 60, 30),
                                    SCREEN_WIDTH // 2, button_y1 + button_height // 2)
        
        self.draw_rounded_rect(SCREEN_WIDTH // 2 - button_width // 2, button_y2,
                               button_width, button_height,
                               (80, 40, 40, 200), radius=12,
                               border_width=2, border_color=(180, 80, 80))
        self.draw_text_with_outline("Press Q to Quit", self.font_small,
                                    (255, 200, 200), (80, 30, 30),
                                    SCREEN_WIDTH // 2, button_y2 + button_height // 2)
        
    def draw_game_complete(self, total_time, total_deaths, best_time):
        self.update_particles()
        
        self.draw_gradient_background((30, 0, 60), (60, 0, 100))
        self.draw_decorative_particles(40)
        
        for i in range(4):
            pulse = 0.7 + 0.3 * math.sin(self.animation_time * 0.05 + i * 0.7)
            radius = int(80 + i * 100)
            alpha = int(50 * pulse)
            
            circle_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            pygame.draw.circle(circle_surface, (255, 215, 0, alpha), 
                             (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4), radius)
            self.screen.blit(circle_surface, (0, 0))
        
        title1_y = SCREEN_HEIGHT // 7
        title2_y = title1_y + 90
        title3_y = title2_y + 70
        
        self.draw_glowing_text("CONGRATULATIONS!", self.font_large,
                               (255, 215, 0), (255, 150, 0),
                               SCREEN_WIDTH // 2, title1_y, glow_intensity=15)
        
        self.draw_text_with_outline("You Have Completed", self.font_medium,
                                    (220, 200, 255), (40, 20, 80),
                                    SCREEN_WIDTH // 2, title2_y)
        
        self.draw_glowing_text("DUAL WORLD ADVENTURE", self.font_medium,
                               (200, 150, 255), (150, 50, 255),
                               SCREEN_WIDTH // 2, title3_y, glow_intensity=8)
        
        box_width = 480
        box_height = 220
        box_x = SCREEN_WIDTH // 2 - box_width // 2
        box_y = title3_y + 80
        
        self.draw_rounded_rect(box_x, box_y, box_width, box_height,
                               (30, 10, 60, 200), radius=15,
                               border_width=4, border_color=(200, 150, 50))
        
        minutes = int(total_time // 60)
        seconds = int(total_time % 60)
        time_str = f"Total Time: {minutes:02d}:{seconds:02d}"
        
        self.draw_glowing_text(time_str, self.font_medium,
                               (150, 255, 150), (50, 200, 50),
                               SCREEN_WIDTH // 2, box_y + 50, glow_intensity=5)
        
        deaths_text = f"Total Deaths: {total_deaths}"
        self.draw_text_with_outline(deaths_text, self.font_medium,
                                    (255, 150, 150), (80, 30, 30),
                                    SCREEN_WIDTH // 2, box_y + 105)
        
        if best_time:
            best_min = int(best_time // 60)
            best_sec = int(best_time % 60)
            best_str = f"Best Time: {best_min:02d}:{best_sec:02d}"
            self.draw_glowing_text(best_str, self.font_small,
                                   (255, 215, 0), (255, 150, 0),
                                   SCREEN_WIDTH // 2, box_y + 165, glow_intensity=4)
        
        button_y1 = box_y + box_height + 40
        button_y2 = button_y1 + 75
        button_width = 320
        button_height = 55
        
        pulse = 0.9 + 0.1 * math.sin(self.animation_time * 0.08)
        self.draw_rounded_rect(SCREEN_WIDTH // 2 - button_width // 2, button_y1,
                               button_width, button_height,
                               (50, 100, 70, int(200 * pulse)), radius=12,
                               border_width=3, border_color=(150, 200, 100))
        
        self.draw_text_with_outline("Press ENTER to Play Again", self.font_small,
                                    (220, 255, 230), (30, 80, 50),
                                    SCREEN_WIDTH // 2, button_y1 + button_height // 2)
        
        self.draw_rounded_rect(SCREEN_WIDTH // 2 - button_width // 2, button_y2,
                               button_width, button_height,
                               (60, 40, 60, 200), radius=12,
                               border_width=2, border_color=(120, 80, 120))
        self.draw_text_with_outline("Press Q to Quit", self.font_small,
                                    (230, 200, 230), (60, 30, 60),
                                    SCREEN_WIDTH // 2, button_y2 + button_height // 2)
        
    def draw_hud(self, current_world, level_number, level_name, time_elapsed, has_key):
        world_text = "REAL WORLD" if current_world == WORLD_REAL else "SHADOW WORLD"
        
        if current_world == WORLD_REAL:
            world_color = (100, 180, 255)
            world_border = (50, 100, 180)
            world_bg = (20, 60, 100)
        else:
            world_color = (180, 120, 255)
            world_border = (100, 50, 150)
            world_bg = (40, 10, 60)
        
        world_box_x = 15
        world_box_y = 60
        world_box_w = 200
        world_box_h = 45
        
        self.draw_rounded_rect(world_box_x, world_box_y, world_box_w, world_box_h,
                               world_bg + (180,), radius=8,
                               border_width=2, border_color=world_border)
        
        self.draw_text_with_outline(world_text, self.font_tiny,
                                    world_color, (10, 10, 30),
                                    world_box_x + world_box_w // 2, world_box_y + world_box_h // 2)
        
        level_box_x = SCREEN_WIDTH - 230
        level_box_y = 10
        level_box_w = 220
        level_box_h = 85
        
        self.draw_rounded_rect(level_box_x, level_box_y, level_box_w, level_box_h,
                               (10, 10, 30, 190), radius=10,
                               border_width=2, border_color=(80, 80, 120))
        
        self.draw_text_with_outline(f"Level {level_number}", self.font_small,
                                    (220, 220, 255), (20, 20, 50),
                                    level_box_x + level_box_w // 2, level_box_y + 25)
        
        self.draw_text_with_outline(level_name, self.font_tiny,
                                    (180, 180, 200), (20, 20, 50),
                                    level_box_x + level_box_w // 2, level_box_y + 50)
        
        minutes = int(time_elapsed // 60)
        seconds = int(time_elapsed % 60)
        time_str = f"{minutes:02d}:{seconds:02d}"
        
        self.draw_glowing_text(time_str, self.font_small,
                               (255, 255, 150), (200, 200, 50),
                               level_box_x + level_box_w // 2, level_box_y + 72, glow_intensity=3)
        
        if has_key:
            key_box_x = 15
            key_box_y = 115
            key_box_w = 120
            key_box_h = 40
            
            self.draw_rounded_rect(key_box_x, key_box_y, key_box_w, key_box_h,
                                   (80, 70, 0, 180), radius=8,
                                   border_width=2, border_color=(255, 215, 0))
            
            key_icon_x = key_box_x + 15
            key_icon_y = key_box_y + 5
            key_surface = pygame.Surface((30, 30), pygame.SRCALPHA)
            pygame.draw.polygon(key_surface, (255, 215, 0), 
                               [(15, 5), (5, 10), (5, 20), (15, 25), (25, 20), (25, 10)])
            self.screen.blit(key_surface, (key_icon_x, key_icon_y))
            
            self.draw_text_with_outline("KEY", self.font_tiny,
                                        (255, 230, 150), (60, 50, 0),
                                        key_box_x + 75, key_box_y + key_box_h // 2)
