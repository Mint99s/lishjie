import pygame
from config import *

class UISystem:
    def __init__(self, screen):
        self.screen = screen
        self.font_large = None
        self.font_medium = None
        self.font_small = None
        
    def load_fonts(self):
        try:
            self.font_large = pygame.font.Font(None, 72)
            self.font_medium = pygame.font.Font(None, 48)
            self.font_small = pygame.font.Font(None, 36)
        except:
            self.font_large = pygame.font.SysFont('arial', 72)
            self.font_medium = pygame.font.SysFont('arial', 48)
            self.font_small = pygame.font.SysFont('arial', 36)
            
    def draw_text(self, text, font, color, x, y, center=True):
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        if center:
            text_rect.center = (x, y)
        else:
            text_rect.topleft = (x, y)
        self.screen.blit(text_surface, text_rect)
        
    def draw_main_menu(self):
        self.screen.fill(SHADOW_SKY)
        
        title_text = "DUAL WORLD"
        subtitle_text = "ADVENTURE"
        
        self.draw_text(title_text, self.font_large, (180, 180, 255), 
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3 - 20)
        self.draw_text(subtitle_text, self.font_medium, (150, 0, 200), 
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3 + 40)
        
        self.draw_text("Press ENTER to Start", self.font_medium, WHITE, 
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50)
        
        self.draw_text("Controls:", self.font_small, LIGHT_GRAY,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT - 150)
        self.draw_text("A/D or Arrow Keys - Move", self.font_small, LIGHT_GRAY,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT - 120)
        self.draw_text("W/Up/Space - Jump", self.font_small, LIGHT_GRAY,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT - 90)
        self.draw_text("SHIFT - Switch Worlds", self.font_small, LIGHT_GRAY,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT - 60)
        self.draw_text("ESC - Pause", self.font_small, LIGHT_GRAY,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30)
        
    def draw_pause_menu(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(150)
        overlay.fill(BLACK)
        self.screen.blit(overlay, (0, 0))
        
        self.draw_text("PAUSED", self.font_large, WHITE, 
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3)
        self.draw_text("Press ESC to Resume", self.font_medium, LIGHT_GRAY,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.draw_text("Press Q to Quit", self.font_medium, LIGHT_GRAY,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60)
        
    def draw_level_complete(self, level_name, level_number, time_elapsed, deaths):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill((0, 50, 100))
        self.screen.blit(overlay, (0, 0))
        
        self.draw_text("LEVEL COMPLETE!", self.font_large, (100, 255, 100), 
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4)
        
        self.draw_text(f"Level {level_number}: {level_name}", self.font_medium, WHITE,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3 + 20)
        
        minutes = int(time_elapsed // 60)
        seconds = int(time_elapsed % 60)
        time_str = f"Time: {minutes:02d}:{seconds:02d}"
        self.draw_text(time_str, self.font_medium, (200, 200, 100),
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        
        self.draw_text(f"Deaths: {deaths}", self.font_medium, (200, 100, 100),
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50)
        
        self.draw_text("Press ENTER for Next Level", self.font_medium, LIGHT_GRAY,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT * 3 // 4)
        
    def draw_game_over(self, deaths):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill((100, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        self.draw_text("GAME OVER", self.font_large, (255, 100, 100), 
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3)
        
        self.draw_text(f"Total Deaths: {deaths}", self.font_medium, WHITE,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        
        self.draw_text("Press ENTER to Retry", self.font_medium, LIGHT_GRAY,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT * 3 // 4)
        self.draw_text("Press Q to Quit", self.font_medium, LIGHT_GRAY,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT * 3 // 4 + 60)
        
    def draw_game_complete(self, total_time, total_deaths, best_time):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(200)
        overlay.fill((50, 0, 100))
        self.screen.blit(overlay, (0, 0))
        
        self.draw_text("CONGRATULATIONS!", self.font_large, (255, 215, 0), 
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 6)
        
        self.draw_text("You Have Completed", self.font_medium, WHITE,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4 + 20)
        self.draw_text("DUAL WORLD ADVENTURE", self.font_large, (180, 180, 255),
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3 + 10)
        
        minutes = int(total_time // 60)
        seconds = int(total_time % 60)
        time_str = f"Total Time: {minutes:02d}:{seconds:02d}"
        self.draw_text(time_str, self.font_medium, (100, 255, 100),
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20)
        
        self.draw_text(f"Total Deaths: {total_deaths}", self.font_medium, (255, 100, 100),
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30)
        
        if best_time:
            best_min = int(best_time // 60)
            best_sec = int(best_time % 60)
            best_str = f"Best Time: {best_min:02d}:{best_sec:02d}"
            self.draw_text(best_str, self.font_medium, (255, 215, 0),
                          SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 80)
        
        self.draw_text("Press ENTER to Play Again", self.font_medium, LIGHT_GRAY,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT * 3 // 4)
        self.draw_text("Press Q to Quit", self.font_medium, LIGHT_GRAY,
                      SCREEN_WIDTH // 2, SCREEN_HEIGHT * 3 // 4 + 60)
        
    def draw_hud(self, current_world, level_number, level_name, time_elapsed, has_key):
        world_text = "REAL WORLD" if current_world == WORLD_REAL else "SHADOW WORLD"
        world_color = REAL_SKY if current_world == WORLD_REAL else (100, 0, 150)
        
        pygame.draw.rect(self.screen, (0, 0, 0, 180), (10, 60, 200, 40))
        s = pygame.Surface((200, 40))
        s.set_alpha(180)
        s.fill((0, 0, 0))
        self.screen.blit(s, (10, 60))
        
        self.draw_text(world_text, self.font_small, world_color, 110, 80)
        
        pygame.draw.rect(self.screen, (0, 0, 0, 180), (SCREEN_WIDTH - 220, 10, 210, 60))
        s2 = pygame.Surface((210, 60))
        s2.set_alpha(180)
        s2.fill((0, 0, 0))
        self.screen.blit(s2, (SCREEN_WIDTH - 220, 10))
        
        self.draw_text(f"Level {level_number}: {level_name}", self.font_small, WHITE,
                      SCREEN_WIDTH - 115, 30)
        
        minutes = int(time_elapsed // 60)
        seconds = int(time_elapsed % 60)
        time_str = f"{minutes:02d}:{seconds:02d}"
        self.draw_text(time_str, self.font_medium, (200, 200, 100),
                      SCREEN_WIDTH - 115, 60)
        
        if has_key:
            key_indicator = pygame.Surface((30, 30), pygame.SRCALPHA)
            pygame.draw.polygon(key_indicator, (255, 215, 0), 
                               [(15, 5), (5, 10), (5, 20), (15, 25), (25, 20), (25, 10)])
            self.screen.blit(key_indicator, (30, 110))
            self.draw_text("KEY", self.font_small, (255, 215, 0), 55, 125)
