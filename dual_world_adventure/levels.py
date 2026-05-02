from game_objects import Platform, Monster, Key, Trap, Door, HiddenPath
from config import *

class Level:
    def __init__(self, assets):
        self.assets = assets
        self.name = ""
        self.level_number = 1
        self.spawn_x = 100
        self.spawn_y = 400
        self.platforms = []
        self.monsters = []
        self.keys = []
        self.traps = []
        self.doors = []
        self.hidden_paths = []
        self.level_width = 2000
        self.background_offset = 0
        
    def setup(self):
        pass
        
    def get_all_objects(self):
        return {
            'platforms': self.platforms,
            'monsters': self.monsters,
            'keys': self.keys,
            'traps': self.traps,
            'doors': self.doors,
            'hidden_paths': self.hidden_paths
        }


class Level1(Level):
    def __init__(self, assets):
        super().__init__(assets)
        self.name = "Awakening"
        self.level_number = 1
        self.spawn_x = 80
        self.spawn_y = 400
        self.level_width = 1500
        self.setup()
        
    def setup(self):
        self.platforms = []
        self.monsters = []
        self.keys = []
        self.traps = []
        self.doors = []
        self.hidden_paths = []
        
        self.platforms.append(Platform(0, 520, 1500, 80, 'both'))
        
        self.platforms.append(Platform(200, 420, 120, 20, 'both'))
        self.platforms.append(Platform(400, 350, 120, 20, 'both'))
        self.platforms.append(Platform(600, 280, 100, 20, 'both'))
        
        self.platforms.append(Platform(800, 400, 80, 20, 'real'))
        self.platforms.append(Platform(900, 350, 80, 20, 'real'))
        self.platforms.append(Platform(850, 300, 100, 20, 'shadow'))
        self.platforms.append(Platform(980, 250, 100, 20, 'shadow'))
        
        self.platforms.append(Platform(1100, 400, 100, 20, 'both'))
        self.platforms.append(Platform(1250, 350, 100, 20, 'both'))
        
        self.monsters.append(Monster(300, 484, self.assets, 250, 450, 'both'))
        self.monsters.append(Monster(1000, 484, self.assets, 950, 1100, 'shadow'))
        
        self.keys.append(Key(630, 240, self.assets, 'both'))
        
        self.traps.append(Trap(500, 500, 80, 20, 'real'))
        self.traps.append(Trap(750, 500, 80, 20, 'shadow'))
        
        self.doors.append(Door(1380, 440, self.assets, locked=True, world_visibility='both'))


class Level2(Level):
    def __init__(self, assets):
        super().__init__(assets)
        self.name = "Mirror's Edge"
        self.level_number = 2
        self.spawn_x = 80
        self.spawn_y = 400
        self.level_width = 1800
        self.setup()
        
    def setup(self):
        self.platforms = []
        self.monsters = []
        self.keys = []
        self.traps = []
        self.doors = []
        self.hidden_paths = []
        
        self.platforms.append(Platform(0, 520, 300, 80, 'both'))
        self.platforms.append(Platform(500, 520, 200, 80, 'real'))
        self.platforms.append(Platform(450, 520, 300, 80, 'shadow'))
        self.platforms.append(Platform(900, 520, 200, 80, 'both'))
        self.platforms.append(Platform(1300, 520, 200, 80, 'both'))
        self.platforms.append(Platform(1600, 520, 200, 80, 'both'))
        
        self.platforms.append(Platform(150, 420, 100, 20, 'both'))
        self.platforms.append(Platform(300, 350, 80, 20, 'real'))
        self.platforms.append(Platform(350, 380, 80, 20, 'shadow'))
        
        self.platforms.append(Platform(700, 380, 100, 20, 'both'))
        self.platforms.append(Platform(850, 300, 80, 20, 'real'))
        self.platforms.append(Platform(800, 250, 100, 20, 'shadow'))
        
        self.platforms.append(Platform(1050, 400, 80, 20, 'both'))
        self.platforms.append(Platform(1180, 350, 80, 20, 'real'))
        self.platforms.append(Platform(1130, 300, 100, 20, 'shadow'))
        
        self.platforms.append(Platform(1450, 380, 100, 20, 'both'))
        
        self.monsters.append(Monster(550, 484, self.assets, 500, 680, 'real'))
        self.monsters.append(Monster(500, 484, self.assets, 450, 730, 'shadow'))
        self.monsters.append(Monster(950, 484, self.assets, 900, 1080, 'both'))
        self.monsters.append(Monster(1350, 484, self.assets, 1300, 1480, 'shadow'))
        
        self.keys.append(Key(730, 340, self.assets, 'both'))
        self.keys.append(Key(1160, 260, self.assets, 'shadow'))
        
        self.traps.append(Trap(380, 500, 100, 20, 'real'))
        self.traps.append(Trap(620, 500, 80, 20, 'shadow'))
        self.traps.append(Trap(1200, 500, 80, 20, 'real'))
        
        self.hidden_paths.append(HiddenPath(350, 360, 100, 50, WORLD_SHADOW))
        self.hidden_paths.append(HiddenPath(800, 230, 120, 50, WORLD_SHADOW))
        
        self.doors.append(Door(1680, 440, self.assets, locked=True, world_visibility='both'))


class Level3(Level):
    def __init__(self, assets):
        super().__init__(assets)
        self.name = "The Labyrinth"
        self.level_number = 3
        self.spawn_x = 80
        self.spawn_y = 200
        self.level_width = 2000
        self.setup()
        
    def setup(self):
        self.platforms = []
        self.monsters = []
        self.keys = []
        self.traps = []
        self.doors = []
        self.hidden_paths = []
        
        self.platforms.append(Platform(0, 300, 200, 20, 'both'))
        
        self.platforms.append(Platform(150, 200, 100, 20, 'both'))
        self.platforms.append(Platform(300, 150, 100, 20, 'real'))
        self.platforms.append(Platform(250, 100, 100, 20, 'shadow'))
        
        self.platforms.append(Platform(450, 200, 100, 20, 'both'))
        self.platforms.append(Platform(600, 250, 100, 20, 'real'))
        self.platforms.append(Platform(550, 180, 100, 20, 'shadow'))
        
        self.platforms.append(Platform(0, 520, 2000, 80, 'both'))
        
        self.platforms.append(Platform(200, 450, 150, 20, 'both'))
        self.platforms.append(Platform(400, 400, 100, 20, 'real'))
        self.platforms.append(Platform(350, 350, 100, 20, 'shadow'))
        
        self.platforms.append(Platform(550, 450, 100, 20, 'both'))
        self.platforms.append(Platform(700, 380, 120, 20, 'real'))
        self.platforms.append(Platform(680, 320, 100, 20, 'shadow'))
        
        self.platforms.append(Platform(850, 450, 100, 20, 'both'))
        self.platforms.append(Platform(1000, 380, 80, 20, 'real'))
        self.platforms.append(Platform(950, 320, 80, 20, 'shadow'))
        self.platforms.append(Platform(1080, 260, 100, 20, 'both'))
        
        self.platforms.append(Platform(1200, 450, 100, 20, 'both'))
        self.platforms.append(Platform(1350, 380, 80, 20, 'real'))
        self.platforms.append(Platform(1300, 320, 100, 20, 'shadow'))
        
        self.platforms.append(Platform(1500, 450, 100, 20, 'both'))
        self.platforms.append(Platform(1650, 380, 100, 20, 'both'))
        
        self.platforms.append(Platform(1800, 450, 150, 20, 'both'))
        
        self.monsters.append(Monster(250, 414, self.assets, 200, 330, 'both'))
        self.monsters.append(Monster(580, 414, self.assets, 550, 630, 'real'))
        self.monsters.append(Monster(400, 484, self.assets, 350, 530, 'shadow'))
        self.monsters.append(Monster(880, 414, self.assets, 850, 930, 'both'))
        self.monsters.append(Monster(1230, 414, self.assets, 1200, 1280, 'shadow'))
        self.monsters.append(Monster(1530, 414, self.assets, 1500, 1580, 'real'))
        
        self.keys.append(Key(300, 110, self.assets, 'real'))
        self.keys.append(Key(280, 60, self.assets, 'shadow'))
        self.keys.append(Key(700, 340, self.assets, 'real'))
        
        self.traps.append(Trap(300, 500, 80, 20, 'real'))
        self.traps.append(Trap(450, 500, 80, 20, 'shadow'))
        self.traps.append(Trap(750, 500, 100, 20, 'both'))
        self.traps.append(Trap(1100, 500, 80, 20, 'shadow'))
        self.traps.append(Trap(1400, 500, 80, 20, 'real'))
        
        self.hidden_paths.append(HiddenPath(250, 80, 120, 50, WORLD_SHADOW))
        self.hidden_paths.append(HiddenPath(680, 300, 120, 50, WORLD_SHADOW))
        self.hidden_paths.append(HiddenPath(950, 300, 100, 50, WORLD_SHADOW))
        
        self.doors.append(Door(1880, 440, self.assets, locked=True, world_visibility='both'))


class Level4(Level):
    def __init__(self, assets):
        super().__init__(assets)
        self.name = "Shadow's Embrace"
        self.level_number = 4
        self.spawn_x = 80
        self.spawn_y = 400
        self.level_width = 2200
        self.setup()
        
    def setup(self):
        self.platforms = []
        self.monsters = []
        self.keys = []
        self.traps = []
        self.doors = []
        self.hidden_paths = []
        
        self.platforms.append(Platform(0, 520, 300, 80, 'both'))
        
        self.platforms.append(Platform(150, 420, 80, 20, 'both'))
        self.platforms.append(Platform(280, 350, 80, 20, 'real'))
        self.platforms.append(Platform(320, 280, 80, 20, 'shadow'))
        
        self.platforms.append(Platform(400, 520, 150, 80, 'real'))
        self.platforms.append(Platform(350, 520, 200, 80, 'shadow'))
        
        self.platforms.append(Platform(450, 380, 100, 20, 'both'))
        self.platforms.append(Platform(600, 320, 80, 20, 'real'))
        self.platforms.append(Platform(550, 250, 100, 20, 'shadow'))
        
        self.platforms.append(Platform(650, 520, 200, 80, 'both'))
        
        self.platforms.append(Platform(700, 420, 100, 20, 'both'))
        self.platforms.append(Platform(850, 350, 80, 20, 'real'))
        self.platforms.append(Platform(800, 280, 100, 20, 'shadow'))
        
        self.platforms.append(Platform(950, 520, 150, 80, 'real'))
        self.platforms.append(Platform(900, 520, 200, 80, 'shadow'))
        
        self.platforms.append(Platform(1000, 400, 100, 20, 'both'))
        self.platforms.append(Platform(1150, 320, 100, 20, 'real'))
        self.platforms.append(Platform(1100, 250, 100, 20, 'shadow'))
        
        self.platforms.append(Platform(1250, 520, 200, 80, 'both'))
        
        self.platforms.append(Platform(1300, 400, 100, 20, 'both'))
        self.platforms.append(Platform(1450, 320, 80, 20, 'real'))
        self.platforms.append(Platform(1400, 250, 100, 20, 'shadow'))
        
        self.platforms.append(Platform(1550, 520, 150, 80, 'real'))
        self.platforms.append(Platform(1500, 520, 200, 80, 'shadow'))
        
        self.platforms.append(Platform(1600, 380, 100, 20, 'both'))
        self.platforms.append(Platform(1750, 300, 100, 20, 'both'))
        
        self.platforms.append(Platform(1850, 520, 350, 80, 'both'))
        self.platforms.append(Platform(1900, 400, 100, 20, 'both'))
        self.platforms.append(Platform(2050, 320, 100, 20, 'both'))
        
        self.monsters.append(Monster(400, 484, self.assets, 350, 530, 'shadow'))
        self.monsters.append(Monster(480, 484, self.assets, 400, 530, 'real'))
        self.monsters.append(Monster(700, 484, self.assets, 650, 830, 'both'))
        self.monsters.append(Monster(950, 484, self.assets, 900, 1080, 'shadow'))
        self.monsters.append(Monster(1000, 484, self.assets, 950, 1030, 'real'))
        self.monsters.append(Monster(1300, 484, self.assets, 1250, 1430, 'both'))
        self.monsters.append(Monster(1550, 484, self.assets, 1500, 1680, 'shadow'))
        self.monsters.append(Monster(1900, 484, self.assets, 1850, 2080, 'both'))
        
        self.keys.append(Key(580, 280, self.assets, 'real'))
        self.keys.append(Key(580, 210, self.assets, 'shadow'))
        self.keys.append(Key(1130, 210, self.assets, 'shadow'))
        self.keys.append(Key(1430, 210, self.assets, 'shadow'))
        
        self.traps.append(Trap(300, 500, 80, 20, 'shadow'))
        self.traps.append(Trap(550, 500, 80, 20, 'real'))
        self.traps.append(Trap(880, 500, 80, 20, 'shadow'))
        self.traps.append(Trap(1130, 500, 80, 20, 'real'))
        self.traps.append(Trap(1430, 500, 80, 20, 'shadow'))
        self.traps.append(Trap(1700, 500, 100, 20, 'both'))
        
        self.hidden_paths.append(HiddenPath(320, 260, 100, 50, WORLD_SHADOW))
        self.hidden_paths.append(HiddenPath(550, 230, 120, 50, WORLD_SHADOW))
        self.hidden_paths.append(HiddenPath(800, 260, 120, 50, WORLD_SHADOW))
        self.hidden_paths.append(HiddenPath(1100, 230, 120, 50, WORLD_SHADOW))
        self.hidden_paths.append(HiddenPath(1400, 230, 120, 50, WORLD_SHADOW))
        
        self.doors.append(Door(2080, 440, self.assets, locked=True, world_visibility='both'))


class Level5(Level):
    def __init__(self, assets):
        super().__init__(assets)
        self.name = "Final Convergence"
        self.level_number = 5
        self.spawn_x = 80
        self.spawn_y = 400
        self.level_width = 2500
        self.setup()
        
    def setup(self):
        self.platforms = []
        self.monsters = []
        self.keys = []
        self.traps = []
        self.doors = []
        self.hidden_paths = []
        
        self.platforms.append(Platform(0, 520, 300, 80, 'both'))
        
        for i in range(8):
            start_x = 200 + i * 100
            if i % 2 == 0:
                self.platforms.append(Platform(start_x, 450 - i * 30, 80, 20, 'real'))
            else:
                self.platforms.append(Platform(start_x, 450 - i * 30, 80, 20, 'shadow'))
        
        self.platforms.append(Platform(1000, 200, 100, 20, 'both'))
        
        self.platforms.append(Platform(800, 520, 100, 80, 'real'))
        self.platforms.append(Platform(750, 520, 150, 80, 'shadow'))
        
        self.platforms.append(Platform(950, 520, 150, 80, 'real'))
        self.platforms.append(Platform(900, 520, 200, 80, 'shadow'))
        
        self.platforms.append(Platform(850, 400, 80, 20, 'both'))
        self.platforms.append(Platform(950, 320, 80, 20, 'real'))
        self.platforms.append(Platform(900, 250, 100, 20, 'shadow'))
        
        self.platforms.append(Platform(1150, 520, 200, 80, 'both'))
        
        self.platforms.append(Platform(1180, 380, 100, 20, 'both'))
        self.platforms.append(Platform(1320, 300, 80, 20, 'real'))
        self.platforms.append(Platform(1270, 230, 100, 20, 'shadow'))
        
        self.platforms.append(Platform(1400, 520, 150, 80, 'real'))
        self.platforms.append(Platform(1350, 520, 200, 80, 'shadow'))
        
        for i in range(6):
            start_x = 1500 + i * 120
            world = 'real' if i % 2 == 0 else 'shadow'
            self.platforms.append(Platform(start_x, 420 - i * 25, 100, 20, world))
            self.platforms.append(Platform(start_x + 40, 350 - i * 25, 80, 20, 'both' if i % 3 == 0 else world))
        
        self.platforms.append(Platform(2200, 200, 100, 20, 'both'))
        
        self.platforms.append(Platform(2000, 520, 500, 80, 'both'))
        self.platforms.append(Platform(2050, 400, 100, 20, 'both'))
        self.platforms.append(Platform(2200, 320, 100, 20, 'both'))
        self.platforms.append(Platform(2350, 400, 100, 20, 'both'))
        
        self.monsters.append(Monster(800, 484, self.assets, 750, 880, 'shadow'))
        self.monsters.append(Monster(850, 484, self.assets, 800, 880, 'real'))
        self.monsters.append(Monster(950, 484, self.assets, 900, 1080, 'shadow'))
        self.monsters.append(Monster(1000, 484, self.assets, 950, 1080, 'real'))
        self.monsters.append(Monster(1200, 484, self.assets, 1150, 1330, 'both'))
        self.monsters.append(Monster(1400, 484, self.assets, 1350, 1530, 'shadow'))
        
        for i in range(4):
            x = 1550 + i * 130
            world = 'shadow' if i % 2 == 0 else 'real'
            self.monsters.append(Monster(x, 484, self.assets, x - 50, x + 100, world))
        
        self.monsters.append(Monster(2100, 484, self.assets, 2000, 2200, 'both'))
        self.monsters.append(Monster(2300, 484, self.assets, 2200, 2450, 'both'))
        
        self.keys.append(Key(980, 280, self.assets, 'real'))
        self.keys.append(Key(930, 210, self.assets, 'shadow'))
        self.keys.append(Key(1300, 260, self.assets, 'real'))
        self.keys.append(Key(1300, 190, self.assets, 'shadow'))
        self.keys.append(Key(2230, 160, self.assets, 'both'))
        
        trap_positions = [
            (300, 'shadow'), (450, 'real'), (600, 'shadow'),
            (850, 'real'), (1050, 'shadow'), (1180, 'real'),
            (1320, 'shadow'), (1500, 'real'), (1700, 'shadow'),
            (1900, 'real'), (2100, 'shadow'), (2300, 'real')
        ]
        
        for pos, world in trap_positions:
            self.traps.append(Trap(pos, 500, 80, 20, world))
        
        self.hidden_paths.append(HiddenPath(900, 230, 120, 50, WORLD_SHADOW))
        self.hidden_paths.append(HiddenPath(1270, 210, 120, 50, WORLD_SHADOW))
        self.hidden_paths.append(HiddenPath(2200, 180, 120, 50, WORLD_SHADOW))
        
        self.doors.append(Door(2380, 440, self.assets, locked=True, world_visibility='both'))
