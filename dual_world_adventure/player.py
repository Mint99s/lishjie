import pygame
from config import *

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, assets):
        super().__init__()
        self.assets = assets
        self.current_world = WORLD_REAL
        self.image = self.assets['real_player']
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = False
        self.has_key = False
        self.health = 3
        self.max_health = 3
        self.invincible = False
        self.invincible_timer = 0
        self.facing_right = True
        self.animation_frame = 0
        self.animation_timer = 0
        
    def switch_world(self):
        if self.current_world == WORLD_REAL:
            self.current_world = WORLD_SHADOW
            self.image = self.assets['shadow_player']
        else:
            self.current_world = WORLD_REAL
            self.image = self.assets['real_player']
        
        if not self.facing_right:
            self.image = pygame.transform.flip(self.image, True, False)
        
    def update(self, platforms, monsters, traps, keys, doors, game):
        keys_pressed = pygame.key.get_pressed()
        
        self.vel_x = 0
        if keys_pressed[pygame.K_a] or keys_pressed[pygame.K_LEFT]:
            self.vel_x = -PLAYER_SPEED
            self.facing_right = False
        if keys_pressed[pygame.K_d] or keys_pressed[pygame.K_RIGHT]:
            self.vel_x = PLAYER_SPEED
            self.facing_right = True
        
        if (keys_pressed[pygame.K_w] or keys_pressed[pygame.K_UP] or keys_pressed[pygame.K_SPACE]) and self.on_ground:
            self.vel_y = PLAYER_JUMP
            self.on_ground = False
        
        self.vel_y += GRAVITY
        if self.vel_y > 15:
            self.vel_y = 15
        
        self.rect.x += self.vel_x
        self.check_horizontal_collision(platforms)
        
        self.rect.y += self.vel_y
        self.on_ground = False
        self.check_vertical_collision(platforms)
        
        if self.invincible:
            self.invincible_timer -= 1
            if self.invincible_timer <= 0:
                self.invincible = False
        
        self.check_monster_collision(monsters)
        self.check_trap_collision(traps)
        self.check_key_collision(keys)
        self.check_door_collision(doors, game)
        
        if self.rect.y > SCREEN_HEIGHT + 100:
            self.take_damage()
            self.respawn(game)
        
        self.update_image()
        
    def check_horizontal_collision(self, platforms):
        for platform in platforms:
            if platform.visible_in_world(self.current_world):
                if self.rect.colliderect(platform.rect):
                    if self.vel_x > 0:
                        self.rect.right = platform.rect.left
                    if self.vel_x < 0:
                        self.rect.left = platform.rect.right
        
    def check_vertical_collision(self, platforms):
        for platform in platforms:
            if platform.visible_in_world(self.current_world):
                if self.rect.colliderect(platform.rect):
                    if self.vel_y > 0:
                        self.rect.bottom = platform.rect.top
                        self.vel_y = 0
                        self.on_ground = True
                    if self.vel_y < 0:
                        self.rect.top = platform.rect.bottom
                        self.vel_y = 0
        
    def check_monster_collision(self, monsters):
        if self.invincible:
            return
            
        for monster in monsters:
            if monster.visible_in_world(self.current_world) and not monster.dead:
                if self.rect.colliderect(monster.rect):
                    if self.vel_y > 0 and self.rect.bottom < monster.rect.centery:
                        monster.die()
                        self.vel_y = PLAYER_JUMP // 2
                    else:
                        self.take_damage()
                        
    def check_trap_collision(self, traps):
        if self.invincible:
            return
            
        for trap in traps:
            if trap.visible_in_world(self.current_world):
                if self.rect.colliderect(trap.rect):
                    self.take_damage()
                    
    def check_key_collision(self, keys):
        for key in keys:
            if not key.collected and key.visible_in_world(self.current_world):
                if self.rect.colliderect(key.rect):
                    key.collect()
                    self.has_key = True
                    
    def check_door_collision(self, doors, game):
        for door in doors:
            if door.visible_in_world(self.current_world):
                if self.rect.colliderect(door.rect):
                    if door.locked:
                        if self.has_key:
                            door.unlock()
                            self.has_key = False
                    else:
                        game.level_complete()
                        
    def take_damage(self):
        if not self.invincible:
            self.health -= 1
            self.invincible = True
            self.invincible_timer = 90
            
    def respawn(self, game):
        self.rect.x = game.current_level.spawn_x
        self.rect.y = game.current_level.spawn_y
        self.vel_x = 0
        self.vel_y = 0
        
    def update_image(self):
        if self.current_world == WORLD_REAL:
            base_image = self.assets['real_player']
        else:
            base_image = self.assets['shadow_player']
            
        if not self.facing_right:
            self.image = pygame.transform.flip(base_image, True, False)
        else:
            self.image = base_image.copy()
            
        if self.invincible and self.invincible_timer % 10 < 5:
            self.image.set_alpha(128)
        else:
            self.image.set_alpha(255)
            
    def draw(self, screen, camera_x, camera_y):
        screen.blit(self.image, (self.rect.x - camera_x, self.rect.y - camera_y))
        
    def draw_health(self, screen, font):
        for i in range(self.max_health):
            x = 20 + i * 35
            y = 20
            if i < self.health:
                pygame.draw.circle(screen, (255, 50, 50), (x, y), 12)
                pygame.draw.circle(screen, (255, 100, 100), (x - 3, y - 3), 5)
            else:
                pygame.draw.circle(screen, (100, 100, 100), (x, y), 12)
                pygame.draw.circle(screen, (150, 150, 150), (x, y), 8)
