import pygame
import sys
import os

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

from config import *
from asset_generator import AssetGenerator
from player import Player
from game_objects import Platform, Monster, Key, Trap, Door, HiddenPath
from levels import Level1, Level2, Level3, Level4, Level5
from ui_system import UISystem

class Game:
    def __init__(self):
        pygame.init()
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Dual World Adventure")
        self.clock = pygame.time.Clock()
        
        self.asset_generator = AssetGenerator()
        self.assets = self.asset_generator.generate_all_assets()
        
        self.ui_system = UISystem(self.screen)
        self.ui_system.load_fonts()
        
        self.state = STATE_MENU
        self.current_level_number = 1
        self.current_level = None
        self.player = None
        
        self.total_time = 0
        self.level_time = 0
        self.total_deaths = 0
        self.level_deaths = 0
        self.best_time = None
        
        self.camera_x = 0
        self.camera_y = 0
        
        self.running = True
        
        self.shift_cooldown = 0
        self.shift_delay = 15
        
        self.world_switch_effect = 0
        self.switch_animation_duration = 20
        
    def load_level(self, level_number):
        levels = {1: Level1, 2: Level2, 3: Level3, 4: Level4, 5: Level5}
        
        if level_number in levels:
            level_class = levels[level_number]
            self.current_level = level_class(self.assets)
            self.current_level_number = level_number
            
            self.player = Player(self.current_level.spawn_x, self.current_level.spawn_y, self.assets)
            
            self.level_time = 0
            self.level_deaths = 0
            self.camera_x = 0
            self.camera_y = 0
            
            print(f"Loaded Level {level_number}: {self.current_level.name}")
            return True
        return False
        
    def reset_game(self):
        self.total_time = 0
        self.total_deaths = 0
        self.current_level_number = 1
        self.load_level(1)
        
    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            
            self.handle_events()
            
            if self.state == STATE_MENU:
                self.update_menu(dt)
                self.draw_menu()
            elif self.state == STATE_PLAYING:
                self.update_playing(dt)
                self.draw_playing()
            elif self.state == STATE_PAUSED:
                self.draw_paused()
            elif self.state == STATE_LEVEL_COMPLETE:
                self.draw_level_complete()
            elif self.state == STATE_GAME_OVER:
                self.draw_game_over()
            elif self.state == STATE_GAME_COMPLETE:
                self.draw_game_complete()
            
            pygame.display.flip()
            
        pygame.quit()
        sys.exit()
        
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                
            if event.type == pygame.KEYDOWN:
                if self.state == STATE_MENU:
                    if event.key == pygame.K_RETURN:
                        self.start_game()
                        
                elif self.state == STATE_PLAYING:
                    if event.key == pygame.K_ESCAPE:
                        self.state = STATE_PAUSED
                    if (event.key == pygame.K_LSHIFT or event.key == pygame.K_RSHIFT):
                        if self.shift_cooldown <= 0:
                            self.switch_world()
                            
                elif self.state == STATE_PAUSED:
                    if event.key == pygame.K_ESCAPE:
                        self.state = STATE_PLAYING
                    if event.key == pygame.K_q:
                        self.state = STATE_MENU
                        
                elif self.state == STATE_LEVEL_COMPLETE:
                    if event.key == pygame.K_RETURN:
                        self.next_level()
                        
                elif self.state == STATE_GAME_OVER:
                    if event.key == pygame.K_RETURN:
                        self.load_level(self.current_level_number)
                        self.state = STATE_PLAYING
                    if event.key == pygame.K_q:
                        self.state = STATE_MENU
                        
                elif self.state == STATE_GAME_COMPLETE:
                    if event.key == pygame.K_RETURN:
                        self.reset_game()
                        self.state = STATE_PLAYING
                    if event.key == pygame.K_q:
                        self.state = STATE_MENU
                        
    def start_game(self):
        self.reset_game()
        self.state = STATE_PLAYING
        
    def switch_world(self):
        if self.player:
            self.player.switch_world()
            self.shift_cooldown = self.shift_delay
            self.world_switch_effect = self.switch_animation_duration
            
    def update_menu(self, dt):
        pass
        
    def update_playing(self, dt):
        if not self.current_level or not self.player:
            return
            
        self.level_time += dt
        self.total_time += dt
        
        if self.shift_cooldown > 0:
            self.shift_cooldown -= 1
            
        if self.world_switch_effect > 0:
            self.world_switch_effect -= 1
            
        self.player.update(
            self.current_level.platforms,
            self.current_level.monsters,
            self.current_level.traps,
            self.current_level.keys,
            self.current_level.doors,
            self
        )
        
        for monster in self.current_level.monsters:
            monster.update()
            
        for key in self.current_level.keys:
            key.update()
            
        if self.player.health <= 0:
            self.total_deaths += 1
            self.level_deaths += 1
            if self.level_deaths >= 10:
                self.state = STATE_GAME_OVER
            else:
                self.player.health = self.player.max_health
                self.player.respawn(self)
                
        self.update_camera()
        
    def update_camera(self):
        if not self.player:
            return
            
        target_x = self.player.rect.centerx - SCREEN_WIDTH // 2
        target_y = self.player.rect.centery - SCREEN_HEIGHT // 2
        
        target_x = max(0, min(target_x, self.current_level.level_width - SCREEN_WIDTH))
        target_y = max(0, min(target_y, SCREEN_HEIGHT - SCREEN_HEIGHT))
        
        self.camera_x += (target_x - self.camera_x) * 0.1
        self.camera_y += (target_y - self.camera_y) * 0.1
        
        self.camera_x = int(self.camera_x)
        self.camera_y = int(self.camera_y)
        
    def level_complete(self):
        print(f"Level {self.current_level_number} Complete!")
        print(f"Time: {self.level_time:.2f}s, Deaths: {self.level_deaths}")
        
        if self.current_level_number >= 5:
            if self.best_time is None or self.total_time < self.best_time:
                self.best_time = self.total_time
            self.state = STATE_GAME_COMPLETE
        else:
            self.state = STATE_LEVEL_COMPLETE
            
    def next_level(self):
        self.current_level_number += 1
        if self.load_level(self.current_level_number):
            self.state = STATE_PLAYING
        else:
            self.state = STATE_GAME_COMPLETE
            
    def draw_menu(self):
        self.ui_system.draw_main_menu()
        
    def draw_playing(self):
        if not self.current_level:
            return
            
        if self.player.current_world == WORLD_REAL:
            background = self.assets['real_background']
        else:
            background = self.assets['shadow_background']
            
        bg_offset_x = (self.camera_x * 0.3) % SCREEN_WIDTH
        self.screen.blit(background, (-bg_offset_x, 0))
        self.screen.blit(background, (-bg_offset_x + SCREEN_WIDTH, 0))
        
        for platform in self.current_level.platforms:
            platform.draw(self.screen, self.assets, self.camera_x, self.camera_y, 
                         self.player.current_world)
                         
        for trap in self.current_level.traps:
            trap.draw(self.screen, self.assets, self.camera_x, self.camera_y,
                     self.player.current_world)
                     
        for door in self.current_level.doors:
            door.draw(self.screen, self.camera_x, self.camera_y,
                     self.player.current_world)
                     
        for key in self.current_level.keys:
            key.draw(self.screen, self.camera_x, self.camera_y,
                    self.player.current_world)
                    
        for hidden_path in self.current_level.hidden_paths:
            hidden_path.draw(self.screen, self.camera_x, self.camera_y,
                           self.player.current_world)
                           
        for monster in self.current_level.monsters:
            monster.draw(self.screen, self.camera_x, self.camera_y,
                        self.player.current_world)
                        
        if self.player:
            self.player.draw(self.screen, self.camera_x, self.camera_y)
            self.player.draw_health(self.screen, self.ui_system.font_small)
            
        self.ui_system.draw_hud(
            self.player.current_world,
            self.current_level_number,
            self.current_level.name,
            self.level_time,
            self.player.has_key
        )
        
        if self.world_switch_effect > 0:
            alpha = int(255 * (self.world_switch_effect / self.switch_animation_duration))
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(alpha // 3)
            if self.player.current_world == WORLD_REAL:
                overlay.fill((0, 0, 100))
            else:
                overlay.fill((100, 0, 100))
            self.screen.blit(overlay, (0, 0))
            
    def draw_paused(self):
        self.draw_playing()
        self.ui_system.draw_pause_menu()
        
    def draw_level_complete(self):
        self.ui_system.draw_level_complete(
            self.current_level.name,
            self.current_level_number,
            self.level_time,
            self.level_deaths
        )
        
    def draw_game_over(self):
        self.ui_system.draw_game_over(self.total_deaths)
        
    def draw_game_complete(self):
        self.ui_system.draw_game_complete(
            self.total_time,
            self.total_deaths,
            self.best_time
        )

if __name__ == "__main__":
    game = Game()
    game.run()
