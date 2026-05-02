import pygame
import random
from config import *

class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, world_visibility='both'):
        super().__init__()
        self.world_visibility = world_visibility
        self.width = width
        self.height = height
        self.rect = pygame.Rect(x, y, width, height)
        
    def visible_in_world(self, world):
        if self.world_visibility == 'both':
            return True
        elif self.world_visibility == 'real' and world == WORLD_REAL:
            return True
        elif self.world_visibility == 'shadow' and world == WORLD_SHADOW:
            return True
        return False
        
    def draw(self, screen, assets, camera_x, camera_y, current_world):
        if not self.visible_in_world(current_world):
            return
            
        if current_world == WORLD_REAL:
            color = REAL_PLATFORM
            platform_asset = assets['real_platform']
        else:
            color = SHADOW_PLATFORM
            platform_asset = assets['shadow_platform']
        
        tile_width = TILE_SIZE
        tile_height = TILE_SIZE
        
        for i in range(0, self.width, tile_width):
            for j in range(0, self.height, tile_height):
                tile_x = self.rect.x + i - camera_x
                tile_y = self.rect.y + j - camera_y
                
                draw_width = min(tile_width, self.width - i)
                draw_height = min(tile_height, self.height - j)
                
                scaled_asset = pygame.transform.scale(platform_asset, (draw_width, draw_height))
                screen.blit(scaled_asset, (tile_x, tile_y))


class Monster(pygame.sprite.Sprite):
    def __init__(self, x, y, assets, patrol_left, patrol_right, world_visibility='both'):
        super().__init__()
        self.assets = assets
        self.world_visibility = world_visibility
        self.image = assets['real_monster']
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.patrol_left = patrol_left
        self.patrol_right = patrol_right
        self.direction = 1
        self.speed = 2
        self.dead = False
        self.death_timer = 0
        self.facing_right = True
        
    def visible_in_world(self, world):
        if self.world_visibility == 'both':
            return True
        elif self.world_visibility == 'real' and world == WORLD_REAL:
            return True
        elif self.world_visibility == 'shadow' and world == WORLD_SHADOW:
            return True
        return False
        
    def update(self):
        if self.dead:
            self.death_timer -= 1
            if self.death_timer <= 0:
                self.kill()
            return
            
        self.rect.x += self.direction * self.speed
        
        if self.rect.left <= self.patrol_left:
            self.direction = 1
            self.facing_right = True
        elif self.rect.right >= self.patrol_right:
            self.direction = -1
            self.facing_right = False
            
    def die(self):
        self.dead = True
        self.death_timer = 30
        
    def draw(self, screen, camera_x, camera_y, current_world):
        if not self.visible_in_world(current_world):
            return
            
        if self.dead:
            safe_timer = max(0, self.death_timer)
            alpha = int(255 * (safe_timer / 30))
            scale_factor = max(0.1, safe_timer / 30)
            new_size = max(1, int(36 * scale_factor))
            
            if current_world == WORLD_REAL:
                image = self.assets['real_monster'].copy()
            else:
                image = self.assets['shadow_monster'].copy()
            image.set_alpha(alpha)
            scaled_image = pygame.transform.scale(image, (new_size, new_size))
            
            offset_x = (36 - new_size) // 2
            offset_y = (36 - new_size) // 2
            draw_x = self.rect.x - camera_x + offset_x
            draw_y = self.rect.y - camera_y + offset_y
        else:
            if current_world == WORLD_REAL:
                image = self.assets['real_monster']
            else:
                image = self.assets['shadow_monster']
            
            if not self.facing_right:
                image = pygame.transform.flip(image, True, False)
            scaled_image = image
            draw_x = self.rect.x - camera_x
            draw_y = self.rect.y - camera_y
            
        screen.blit(scaled_image, (draw_x, draw_y))


class Key(pygame.sprite.Sprite):
    def __init__(self, x, y, assets, world_visibility='both'):
        super().__init__()
        self.assets = assets
        self.world_visibility = world_visibility
        self.image = assets['key']
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.collected = False
        self.float_offset = 0
        self.float_direction = 1
        
    def visible_in_world(self, world):
        if self.world_visibility == 'both':
            return True
        elif self.world_visibility == 'real' and world == WORLD_REAL:
            return True
        elif self.world_visibility == 'shadow' and world == WORLD_SHADOW:
            return True
        return False
        
    def update(self):
        if self.collected:
            return
            
        self.float_offset += self.float_direction * 0.5
        if self.float_offset > 5 or self.float_offset < -5:
            self.float_direction *= -1
            
    def collect(self):
        self.collected = True
        
    def draw(self, screen, camera_x, camera_y, current_world):
        if self.collected or not self.visible_in_world(current_world):
            return
            
        draw_rect = self.rect.copy()
        draw_rect.y += self.float_offset
        screen.blit(self.image, (draw_rect.x - camera_x, draw_rect.y - camera_y))


class Trap(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, world_visibility='both'):
        super().__init__()
        self.world_visibility = world_visibility
        self.width = width
        self.height = height
        self.rect = pygame.Rect(x, y, width, height)
        
    def visible_in_world(self, world):
        if self.world_visibility == 'both':
            return True
        elif self.world_visibility == 'real' and world == WORLD_REAL:
            return True
        elif self.world_visibility == 'shadow' and world == WORLD_SHADOW:
            return True
        return False
        
    def draw(self, screen, assets, camera_x, camera_y, current_world):
        if not self.visible_in_world(current_world):
            return
            
        if current_world == WORLD_REAL:
            trap_asset = assets['real_trap']
        else:
            trap_asset = assets['shadow_trap']
        
        tile_width = TILE_SIZE
        
        for i in range(0, self.width, tile_width):
            tile_x = self.rect.x + i - camera_x
            tile_y = self.rect.y - camera_y
            
            draw_width = min(tile_width, self.width - i)
            
            if draw_width != tile_width:
                scaled_asset = pygame.transform.scale(trap_asset, (draw_width, self.height))
            else:
                scaled_asset = trap_asset
                
            screen.blit(scaled_asset, (tile_x, tile_y))


class Door(pygame.sprite.Sprite):
    def __init__(self, x, y, assets, locked=False, world_visibility='both'):
        super().__init__()
        self.assets = assets
        self.world_visibility = world_visibility
        self.locked = locked
        self.width = TILE_SIZE
        self.height = TILE_SIZE * 2
        self.rect = pygame.Rect(x, y, self.width, self.height)
        
    def visible_in_world(self, world):
        if self.world_visibility == 'both':
            return True
        elif self.world_visibility == 'real' and world == WORLD_REAL:
            return True
        elif self.world_visibility == 'shadow' and world == WORLD_SHADOW:
            return True
        return False
        
    def unlock(self):
        self.locked = False
        
    def draw(self, screen, camera_x, camera_y, current_world):
        if not self.visible_in_world(current_world):
            return
            
        if current_world == WORLD_REAL:
            if self.locked:
                door_asset = self.assets['real_door_locked']
            else:
                door_asset = self.assets['real_door']
        else:
            if self.locked:
                door_asset = self.assets['shadow_door_locked']
            else:
                door_asset = self.assets['shadow_door']
                
        screen.blit(door_asset, (self.rect.x - camera_x, self.rect.y - camera_y))


class HiddenPath:
    def __init__(self, x, y, width, height, reveal_world):
        self.rect = pygame.Rect(x, y, width, height)
        self.reveal_world = reveal_world
        self.visible = False
        
    def check_reveal(self, current_world):
        self.visible = (current_world == self.reveal_world)
        return self.visible
        
    def draw(self, screen, camera_x, camera_y, current_world):
        if not self.check_reveal(current_world):
            return
            
        if self.reveal_world == WORLD_REAL:
            color = (50, 200, 50)
        else:
            color = (150, 0, 200)
            
        pygame.draw.rect(screen, color, 
                        (self.rect.x - camera_x, self.rect.y - camera_y, 
                         self.rect.width, self.rect.height), 3)
                         
        s = pygame.Surface((self.rect.width, self.rect.height))
        s.set_alpha(50)
        s.fill(color)
        screen.blit(s, (self.rect.x - camera_x, self.rect.y - camera_y))
