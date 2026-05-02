import pygame
import random
from config import *

class AssetGenerator:
    def __init__(self):
        self.assets = {}
        
    def generate_all_assets(self):
        self.generate_backgrounds()
        self.generate_player()
        self.generate_platforms()
        self.generate_monsters()
        self.generate_items()
        self.generate_traps()
        self.generate_doors()
        return self.assets
    
    def generate_backgrounds(self):
        real_background = self._generate_world_background(REAL_SKY, REAL_GROUND, False)
        shadow_background = self._generate_world_background(SHADOW_SKY, SHADOW_GROUND, True)
        
        self.assets['real_background'] = real_background
        self.assets['shadow_background'] = shadow_background
    
    def _generate_world_background(self, sky_color, ground_color, is_shadow):
        background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        background.fill(sky_color)
        
        if is_shadow:
            for _ in range(30):
                x = random.randint(0, SCREEN_WIDTH)
                y = random.randint(0, SCREEN_HEIGHT // 2)
                size = random.randint(2, 6)
                brightness = random.randint(100, 255)
                pygame.draw.circle(background, (brightness, brightness, brightness), (x, y), size)
        else:
            for _ in range(8):
                x = random.randint(-100, SCREEN_WIDTH)
                y = random.randint(30, 200)
                self._draw_cloud(background, x, y)
        
        pygame.draw.rect(background, ground_color, (0, SCREEN_HEIGHT - 80, SCREEN_WIDTH, 80))
        
        for x in range(0, SCREEN_WIDTH, 40):
            if is_shadow:
                pygame.draw.rect(background, (40, 40, 60), (x, SCREEN_HEIGHT - 80, 20, 5))
            else:
                pygame.draw.rect(background, (34, 139, 34), (x, SCREEN_HEIGHT - 85, 25, 10))
        
        return background
    
    def _draw_cloud(self, surface, x, y):
        cloud_color = (255, 255, 255)
        pygame.draw.circle(surface, cloud_color, (x, y), 25)
        pygame.draw.circle(surface, cloud_color, (x + 30, y - 10), 30)
        pygame.draw.circle(surface, cloud_color, (x + 60, y), 25)
        pygame.draw.rect(surface, cloud_color, (x + 5, y, 50, 20))
    
    def generate_player(self):
        real_player = self._generate_player_sprite(REAL_PLAYER, False)
        shadow_player = self._generate_player_sprite(SHADOW_PLAYER, True)
        
        self.assets['real_player'] = real_player
        self.assets['shadow_player'] = shadow_player
    
    def _generate_player_sprite(self, color, is_shadow):
        size = 32
        sprite = pygame.Surface((size, size), pygame.SRCALPHA)
        
        body_rect = pygame.Rect(8, 10, 16, 18)
        pygame.draw.rect(sprite, color, body_rect)
        
        pygame.draw.circle(sprite, color, (16, 8), 8)
        
        eye_color = WHITE if is_shadow else BLACK
        pygame.draw.rect(sprite, eye_color, (12, 6, 3, 3))
        pygame.draw.rect(sprite, eye_color, (18, 6, 3, 3))
        
        pygame.draw.rect(sprite, color, (10, 28, 5, 4))
        pygame.draw.rect(sprite, color, (18, 28, 5, 4))
        
        return sprite
    
    def generate_platforms(self):
        real_platform = self._generate_platform_sprite(REAL_PLATFORM, False)
        shadow_platform = self._generate_platform_sprite(SHADOW_PLATFORM, True)
        
        self.assets['real_platform'] = real_platform
        self.assets['shadow_platform'] = shadow_platform
    
    def _generate_platform_sprite(self, color, is_shadow):
        sprite = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
        
        pygame.draw.rect(sprite, color, (0, 0, TILE_SIZE, TILE_SIZE))
        
        if is_shadow:
            for i in range(0, TILE_SIZE, 8):
                pygame.draw.line(sprite, (150, 0, 200), (i, 0), (i, TILE_SIZE), 1)
                pygame.draw.line(sprite, (150, 0, 200), (0, i), (TILE_SIZE, i), 1)
        else:
            highlight = (min(255, color[0] + 50), min(255, color[1] + 50), min(255, color[2] + 50))
            pygame.draw.rect(sprite, highlight, (0, 0, TILE_SIZE, 4))
            pygame.draw.rect(sprite, highlight, (0, 0, 4, TILE_SIZE))
        
        return sprite
    
    def generate_monsters(self):
        real_monster = self._generate_monster_sprite(REAL_MONSTER, False)
        shadow_monster = self._generate_monster_sprite(SHADOW_MONSTER, True)
        
        self.assets['real_monster'] = real_monster
        self.assets['shadow_monster'] = shadow_monster
    
    def _generate_monster_sprite(self, color, is_shadow):
        size = 36
        sprite = pygame.Surface((size, size), pygame.SRCALPHA)
        
        pygame.draw.ellipse(sprite, color, (2, 8, 32, 26))
        
        eye_color = WHITE if is_shadow else BLACK
        pygame.draw.circle(sprite, eye_color, (12, 18), 4)
        pygame.draw.circle(sprite, eye_color, (24, 18), 4)
        
        pupil_color = BLACK if is_shadow else WHITE
        pygame.draw.circle(sprite, pupil_color, (12, 18), 2)
        pygame.draw.circle(sprite, pupil_color, (24, 18), 2)
        
        mouth_color = (50, 0, 0) if is_shadow else (100, 0, 0)
        pygame.draw.rect(sprite, mouth_color, (8, 26, 20, 6))
        pygame.draw.rect(sprite, WHITE, (10, 26, 4, 4))
        pygame.draw.rect(sprite, WHITE, (22, 26, 4, 4))
        
        pygame.draw.polygon(sprite, color, [(6, 8), (2, 0), (10, 6)])
        pygame.draw.polygon(sprite, color, [(30, 8), (34, 0), (26, 6)])
        
        return sprite
    
    def generate_items(self):
        key_sprite = self._generate_key_sprite()
        self.assets['key'] = key_sprite
        
        health_sprite = self._generate_health_sprite()
        self.assets['health'] = health_sprite
    
    def _generate_key_sprite(self):
        size = 24
        sprite = pygame.Surface((size, size), pygame.SRCALPHA)
        
        pygame.draw.circle(sprite, REAL_KEY, (8, 8), 7)
        pygame.draw.circle(sprite, (100, 80, 0), (8, 8), 4)
        
        pygame.draw.rect(sprite, REAL_KEY, (8, 6, 14, 5))
        
        pygame.draw.rect(sprite, REAL_KEY, (16, 11, 5, 7))
        pygame.draw.rect(sprite, REAL_KEY, (12, 11, 5, 5))
        
        return sprite
    
    def _generate_health_sprite(self):
        size = 28
        sprite = pygame.Surface((size, size), pygame.SRCALPHA)
        
        color = (255, 50, 50)
        pygame.draw.polygon(sprite, color, [
            (14, 8), (8, 4), (4, 10), (4, 16),
            (14, 26), (24, 16), (24, 10), (20, 4)
        ])
        
        highlight = (255, 150, 150)
        pygame.draw.polygon(sprite, highlight, [
            (12, 8), (8, 6), (6, 10), (12, 14)
        ])
        
        return sprite
    
    def generate_traps(self):
        real_trap = self._generate_trap_sprite(REAL_TRAP, False)
        shadow_trap = self._generate_trap_sprite(SHADOW_TRAP, True)
        
        self.assets['real_trap'] = real_trap
        self.assets['shadow_trap'] = shadow_trap
    
    def _generate_trap_sprite(self, color, is_shadow):
        size = TILE_SIZE
        sprite = pygame.Surface((size, size), pygame.SRCALPHA)
        
        pygame.draw.rect(sprite, color, (0, size - 10, size, 10))
        
        spike_color = (200, 200, 200) if is_shadow else (150, 150, 150)
        for i in range(0, size, 8):
            pygame.draw.polygon(sprite, spike_color, [
                (i + 2, size - 10),
                (i + 4, size - 22),
                (i + 6, size - 10)
            ])
        
        return sprite
    
    def generate_doors(self):
        real_door = self._generate_door_sprite(REAL_DOOR, False)
        shadow_door = self._generate_door_sprite(SHADOW_DOOR, True)
        
        self.assets['real_door'] = real_door
        self.assets['shadow_door'] = shadow_door
        
        real_door_locked = self._generate_door_sprite(REAL_DOOR, False, True)
        shadow_door_locked = self._generate_door_sprite(SHADOW_DOOR, True, True)
        
        self.assets['real_door_locked'] = real_door_locked
        self.assets['shadow_door_locked'] = shadow_door_locked
    
    def _generate_door_sprite(self, color, is_shadow, locked=False):
        width = TILE_SIZE
        height = TILE_SIZE * 2
        sprite = pygame.Surface((width, height), pygame.SRCALPHA)
        
        frame_color = (80, 40, 20) if is_shadow else (100, 50, 20)
        pygame.draw.rect(sprite, frame_color, (0, 0, width, height), 3)
        
        pygame.draw.rect(sprite, color, (3, 3, width - 6, height - 6))
        
        highlight = (min(255, color[0] + 30), min(255, color[1] + 30), min(255, color[2] + 30))
        pygame.draw.rect(sprite, highlight, (6, 6, width - 12, 20))
        pygame.draw.rect(sprite, highlight, (6, 30, width - 12, 20))
        
        pygame.draw.circle(sprite, (200, 180, 0), (width - 10, height // 2), 4)
        
        if locked:
            lock_color = (50, 50, 50)
            pygame.draw.rect(sprite, lock_color, (width // 2 - 6, height // 2 - 8, 12, 16))
            pygame.draw.rect(sprite, (200, 180, 0), (width // 2 - 8, height // 2 - 18, 16, 12), 3)
        
        return sprite
