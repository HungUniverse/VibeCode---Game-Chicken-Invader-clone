import pygame
import random
import math
import os
import wave
import struct

pygame.init()
pygame.mixer.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Chicken Invaders Clone - Epic Boss Edition")

# --- Colors ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
CYAN = (0, 255, 255)
PURPLE = (200, 0, 255)

# --- Procedural Graphics ---
def create_player_img():
    surf = pygame.Surface((70, 70), pygame.SRCALPHA)
    # Lửa động cơ (Thrust)
    pygame.draw.polygon(surf, ORANGE, [(25, 60), (45, 60), (35, 70)])
    pygame.draw.polygon(surf, YELLOW, [(30, 60), (40, 60), (35, 66)])
    
    # Cánh phụ (Lower Wings)
    pygame.draw.polygon(surf, (80, 80, 100), [(35, 30), (5, 65), (25, 60)])
    pygame.draw.polygon(surf, (80, 80, 100), [(35, 30), (65, 65), (45, 60)])
    
    # Cánh chính (Main Wings)
    pygame.draw.polygon(surf, (40, 120, 220), [(35, 10), (0, 50), (20, 50)])
    pygame.draw.polygon(surf, (40, 120, 220), [(35, 10), (70, 50), (50, 50)])
    
    # Thân máy bay (Fuselage)
    pygame.draw.polygon(surf, (220, 220, 230), [(35, 0), (20, 50), (50, 50)])
    pygame.draw.polygon(surf, (150, 150, 160), [(35, 0), (20, 50), (35, 45)]) # Đổ bóng
    
    # Súng (Guns)
    pygame.draw.rect(surf, (100, 100, 100), [10, 45, 6, 15])
    pygame.draw.rect(surf, (100, 100, 100), [54, 45, 6, 15])
    
    # Buồng lái (Cockpit)
    pygame.draw.ellipse(surf, CYAN, [30, 20, 10, 20])
    pygame.draw.ellipse(surf, WHITE, [32, 22, 4, 8]) # Điểm sáng
    return surf

def create_chicken_img():
    surf = pygame.Surface((48, 48), pygame.SRCALPHA)
    pygame.draw.line(surf, ORANGE, (18, 35), (15, 45), 2)
    pygame.draw.line(surf, ORANGE, (30, 35), (33, 45), 2)
    pygame.draw.ellipse(surf, (250, 240, 220), [8, 10, 32, 30])
    pygame.draw.ellipse(surf, (230, 220, 200), [2, 18, 12, 16])
    pygame.draw.ellipse(surf, (230, 220, 200), [34, 18, 12, 16])
    pygame.draw.ellipse(surf, RED, [20, 2, 8, 12])
    pygame.draw.ellipse(surf, RED, [14, 5, 6, 8])
    pygame.draw.ellipse(surf, RED, [28, 5, 6, 8])
    pygame.draw.polygon(surf, ORANGE, [(24, 25), (16, 32), (32, 32)])
    pygame.draw.circle(surf, WHITE, (18, 20), 5)
    pygame.draw.circle(surf, WHITE, (30, 20), 5)
    pygame.draw.circle(surf, BLACK, (18, 20), 2)
    pygame.draw.circle(surf, BLACK, (30, 20), 2)
    pygame.draw.line(surf, BLACK, (14, 15), (20, 17), 2)
    pygame.draw.line(surf, BLACK, (34, 15), (28, 17), 2)
    return surf

def create_boss_img():
    surf = pygame.Surface((150, 150), pygame.SRCALPHA)
    # Chân khổng lồ
    pygame.draw.line(surf, ORANGE, (50, 110), (40, 140), 8)
    pygame.draw.line(surf, ORANGE, (100, 110), (110, 140), 8)
    # Thân
    pygame.draw.ellipse(surf, (255, 230, 200), [10, 30, 130, 100])
    # Cánh
    pygame.draw.ellipse(surf, (220, 200, 180), [0, 60, 40, 50])
    pygame.draw.ellipse(surf, (220, 200, 180), [110, 60, 40, 50])
    # Mào gà
    pygame.draw.ellipse(surf, RED, [65, 0, 20, 35])
    pygame.draw.ellipse(surf, RED, [45, 10, 15, 25])
    pygame.draw.ellipse(surf, RED, [90, 10, 15, 25])
    # Mỏ
    pygame.draw.polygon(surf, ORANGE, [(75, 70), (45, 95), (105, 95)])
    # Mắt
    pygame.draw.circle(surf, WHITE, (55, 55), 15)
    pygame.draw.circle(surf, WHITE, (95, 55), 15)
    pygame.draw.circle(surf, RED, (55, 55), 6) # Mắt quỷ
    pygame.draw.circle(surf, RED, (95, 55), 6)
    pygame.draw.line(surf, BLACK, (35, 35), (65, 45), 6)
    pygame.draw.line(surf, BLACK, (115, 35), (85, 45), 6)
    return surf

def create_bullet_img(color_inner, color_outer, shape="rect"):
    surf = pygame.Surface((12, 24), pygame.SRCALPHA)
    if shape == "rect":
        pygame.draw.rect(surf, color_outer, [2, 0, 8, 24], border_radius=4)
        pygame.draw.rect(surf, color_inner, [4, 2, 4, 20], border_radius=4)
    elif shape == "circle": # Plasma
        pygame.draw.circle(surf, color_outer, (6, 12), 6)
        pygame.draw.circle(surf, color_inner, (6, 12), 3)
    elif shape == "missile": # Missile
        pygame.draw.polygon(surf, color_outer, [(6, 0), (2, 8), (2, 24), (10, 24), (10, 8)])
        pygame.draw.polygon(surf, color_inner, [(6, 4), (4, 10), (4, 20), (8, 20), (8, 10)])
    return surf

egg_img = pygame.Surface((16, 20), pygame.SRCALPHA)
pygame.draw.ellipse(egg_img, (255, 250, 240), [0, 0, 16, 20])
pygame.draw.ellipse(egg_img, (200, 190, 180), [0, 0, 16, 20], 2)

boss_egg_img = pygame.Surface((30, 40), pygame.SRCALPHA)
pygame.draw.ellipse(boss_egg_img, (255, 200, 200), [0, 0, 30, 40])
pygame.draw.ellipse(boss_egg_img, RED, [0, 0, 30, 40], 3)

def create_powerup_img(type_name):
    surf = pygame.Surface((30, 30), pygame.SRCALPHA)
    if type_name == "upgrade":
        pygame.draw.rect(surf, GREEN, [0, 0, 30, 30], border_radius=5)
        pygame.draw.polygon(surf, WHITE, [(15, 6), (6, 20), (24, 20)])
        pygame.draw.rect(surf, WHITE, [11, 20, 8, 6])
    elif type_name == "laser":
        pygame.draw.rect(surf, CYAN, [0, 0, 30, 30], border_radius=5)
        draw_text(surf, "L", 24, 15, 3, WHITE)
    elif type_name == "fire":
        pygame.draw.rect(surf, RED, [0, 0, 30, 30], border_radius=5)
        draw_text(surf, "F", 24, 15, 3, WHITE)
    elif type_name == "lightning":
        pygame.draw.rect(surf, BLUE, [0, 0, 30, 30], border_radius=5)
        draw_text(surf, "E", 24, 15, 3, WHITE)
    elif type_name == "explosive":
        pygame.draw.rect(surf, ORANGE, [0, 0, 30, 30], border_radius=5)
        draw_text(surf, "B", 24, 15, 3, WHITE)
    pygame.draw.rect(surf, WHITE, [2, 2, 26, 26], 2, border_radius=5)
    return surf

player_img = create_player_img()
chicken_img = create_chicken_img()
boss_img = create_boss_img()
bullet_imgs = {
    "laser": create_bullet_img(WHITE, CYAN, "rect"),
    "explosive": create_bullet_img(YELLOW, ORANGE, "circle")
}

_font_cache = {}
def draw_text(surf, text, size, x, y, color=WHITE):
    if size not in _font_cache:
        _font_cache[size] = pygame.font.SysFont('tahoma', size, bold=True)
    font = _font_cache[size]
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    surf.blit(text_surface, text_rect)

powerup_imgs = {
    "upgrade": create_powerup_img("upgrade"),
    "laser": create_powerup_img("laser"),
    "fire": create_powerup_img("fire"),
    "lightning": create_powerup_img("lightning"),
    "explosive": create_powerup_img("explosive")
}

# --- Sound ---
def generate_sound(sound_type):
    file_name = f"sfx_{sound_type}.wav"
    if os.path.exists(file_name): return file_name
    sample_rate = 44100
    frames = []
    if sound_type == "shoot":
        for i in range(int(sample_rate * 0.05)):
            freq = 1200 - (i / (sample_rate * 0.05)) * 800
            val = int(math.sin(2 * math.pi * freq * (i / sample_rate)) * 8000)
            frames.append(struct.pack("<h", val))
    elif sound_type == "explosion":
        for i in range(int(sample_rate * 0.2)):
            val = int(random.randint(-15000, 15000) * (1.0 - i/(sample_rate * 0.2)))
            frames.append(struct.pack("<h", val))
    elif sound_type == "powerup":
        for i in range(int(sample_rate * 0.3)):
            freq = 400 + int((i / (sample_rate * 0.3)) * 5) * 150
            val = int(math.sin(2 * math.pi * freq * (i / sample_rate)) * 10000)
            frames.append(struct.pack("<h", val))
    elif sound_type == "boss_hit":
        for i in range(int(sample_rate * 0.1)):
            val = int(random.randint(-10000, 10000) * (1.0 - i/(sample_rate * 0.1)))
            frames.append(struct.pack("<h", val))
            
    with wave.open(file_name, 'w') as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(b''.join(frames))
    return file_name

try:
    shoot_snd = pygame.mixer.Sound(generate_sound("shoot"))
    explosion_snd = pygame.mixer.Sound(generate_sound("explosion"))
    powerup_snd = pygame.mixer.Sound(generate_sound("powerup"))
    boss_hit_snd = pygame.mixer.Sound(generate_sound("boss_hit"))
    shoot_snd.set_volume(0.2)
    explosion_snd.set_volume(0.3)
    powerup_snd.set_volume(0.5)
    boss_hit_snd.set_volume(0.4)
except:
    shoot_snd = explosion_snd = powerup_snd = boss_hit_snd = None

def draw_hp_bar(surf, x, y, hp, max_hp, width, height, color):
    if hp < 0: hp = 0
    fill = (hp / max_hp) * width
    outline_rect = pygame.Rect(x, y, width, height)
    fill_rect = pygame.Rect(x, y, fill, height)
    pygame.draw.rect(surf, color, fill_rect)
    pygame.draw.rect(surf, WHITE, outline_rect, 2)

# --- Classes ---
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = player_img
        self.rect = self.image.get_rect()
        self.rect.centerx = WIDTH // 2
        self.rect.bottom = HEIGHT - 20
        self.speed = 8
        self.gun_level = 1
        self.gun_type = "laser"
        self.last_shot = pygame.time.get_ticks()
        self.max_hp = 20.0
        self.hp = self.max_hp
        self.invulnerable_until = 0

    def update(self):
        now = pygame.time.get_ticks()
        if now < self.invulnerable_until:
            if (now // 100) % 2 == 0:
                self.image = pygame.Surface((0,0))
            else:
                self.image = player_img
        else:
            self.image = player_img

        keystate = pygame.key.get_pressed()
        if keystate[pygame.K_LEFT] or keystate[pygame.K_a]: self.rect.x -= self.speed
        if keystate[pygame.K_RIGHT] or keystate[pygame.K_d]: self.rect.x += self.speed
        if keystate[pygame.K_UP] or keystate[pygame.K_w]: self.rect.y -= self.speed
        if keystate[pygame.K_DOWN] or keystate[pygame.K_s]: self.rect.y += self.speed
        if keystate[pygame.K_SPACE]: self.shoot()

        if self.rect.right > WIDTH: self.rect.right = WIDTH
        if self.rect.left < 0: self.rect.left = 0
        if self.rect.bottom > HEIGHT: self.rect.bottom = HEIGHT
        if self.rect.top < 0: self.rect.top = 0

    def draw_hp(self, surface):
        draw_hp_bar(surface, 10, HEIGHT - 25, self.hp, self.max_hp, 200, 15, GREEN)
        draw_text(surface, f"HP: {int(self.hp)}/{int(self.max_hp)}", 16, 110, HEIGHT - 45, WHITE)

    def get_shoot_delay(self):
        if self.gun_type == "laser": return max(80, 150 - self.gun_level * 20)
        elif self.gun_type == "fire": return 50
        elif self.gun_type == "lightning": return 250
        elif self.gun_type == "explosive": return 500
        return 150

    def shoot(self):
        now = pygame.time.get_ticks()
        if now - self.last_shot > self.get_shoot_delay():
            self.last_shot = now
            if shoot_snd: shoot_snd.play()
            
            if self.gun_type == "laser":
                if self.gun_level == 1:
                    all_sprites.add(Bullet(self.rect.centerx, self.rect.top, "laser"))
                elif self.gun_level == 2:
                    all_sprites.add(Bullet(self.rect.left + 20, self.rect.top, "laser"))
                    all_sprites.add(Bullet(self.rect.right - 20, self.rect.top, "laser"))
                else:
                    spread = 0.1
                    all_sprites.add(Bullet(self.rect.left + 15, self.rect.top, "laser", angle=-spread))
                    all_sprites.add(Bullet(self.rect.right - 15, self.rect.top, "laser", angle=spread))
                    all_sprites.add(Bullet(self.rect.centerx, self.rect.top - 10, "laser"))
                    if self.gun_level >= 4:
                        all_sprites.add(Bullet(self.rect.left, self.rect.top + 10, "laser", angle=-spread*2))
                        all_sprites.add(Bullet(self.rect.right, self.rect.top + 10, "laser", angle=spread*2))
            
            elif self.gun_type == "fire":
                count = 2 + self.gun_level
                for _ in range(count):
                    dx = random.uniform(-1.5, 1.5) * self.gun_level
                    dy = random.uniform(-10, -15)
                    all_sprites.add(FireParticle(self.rect.centerx, self.rect.top, dx, dy, self.gun_level))
                    
            elif self.gun_type == "lightning":
                all_sprites.add(LightningBeam(self.rect.centerx, self.rect.top, self.gun_level))
                if self.gun_level >= 3:
                    all_sprites.add(LightningBeam(self.rect.left, self.rect.top + 10, self.gun_level))
                    all_sprites.add(LightningBeam(self.rect.right, self.rect.top + 10, self.gun_level))
                    
            elif self.gun_type == "explosive":
                all_sprites.add(BombBullet(self.rect.centerx, self.rect.top, self.gun_level))
                if self.gun_level >= 2:
                    all_sprites.add(BombBullet(self.rect.left, self.rect.top + 10, self.gun_level, angle=-3))
                    all_sprites.add(BombBullet(self.rect.right, self.rect.top + 10, self.gun_level, angle=3))

class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, b_type="laser", angle=0):
        super().__init__()
        self.image = bullet_imgs["laser"]
        self.rect = self.image.get_rect()
        self.rect.bottom = y
        self.rect.centerx = x
        self.speedy = -18
        self.damage = 0.4
        self.speedx = angle * abs(self.speedy)
        bullets.add(self)

    def update(self):
        self.rect.y += self.speedy
        self.rect.x += self.speedx
        if self.rect.bottom < 0 or self.rect.left < 0 or self.rect.right > WIDTH:
            self.kill()

class FireParticle(pygame.sprite.Sprite):
    def __init__(self, x, y, dx, dy, level):
        super().__init__()
        self.damage = 0.05 + (level * 0.02)
        self.size = 15 + level * 2
        self.image = pygame.Surface((self.size, self.size), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.dx = dx
        self.dy = dy
        self.life = 255
        bullets.add(self)

    def update(self):
        self.rect.x += self.dx
        self.rect.y += self.dy
        self.life -= 15
        self.size -= 0.5
        if self.life <= 0 or self.size <= 0:
            self.kill()
        else:
            self.image.fill((0,0,0,0))
            pygame.draw.circle(self.image, (255, random.randint(100, 200), 0, int(self.life)), (int(self.size/2), int(self.size/2)), int(self.size/2))

class LightningBeam(pygame.sprite.Sprite):
    def __init__(self, x, y_start, level):
        super().__init__()
        self.image = pygame.Surface((40, y_start), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.midbottom = (x, y_start)
        self.timer = pygame.time.get_ticks()
        self.duration = 150
        
        for enemy in chickens:
            if enemy.rect.colliderect(self.rect):
                enemy.hp -= 0.5 + (level * 0.1)
                if isinstance(enemy, Boss) and boss_hit_snd: boss_hit_snd.play()

    def update(self):
        now = pygame.time.get_ticks()
        if now - self.timer > self.duration:
            self.kill()
        else:
            self.image.fill((0,0,0,0))
            points = []
            curr_x = 20
            curr_y = self.rect.height
            points.append((curr_x, curr_y))
            while curr_y > 0:
                curr_y -= random.randint(15, 40)
                curr_x = 20 + random.randint(-15, 15)
                points.append((curr_x, curr_y))
            pygame.draw.lines(self.image, CYAN, False, points, 3)
            pygame.draw.lines(self.image, WHITE, False, points, 1)

class BombBullet(pygame.sprite.Sprite):
    def __init__(self, x, y, level, angle=0):
        super().__init__()
        self.level = level
        self.image = bullet_imgs["explosive"]
        self.rect = self.image.get_rect()
        self.rect.bottom = y
        self.rect.centerx = x
        self.speedy = -6
        self.speedx = angle
        self.is_bomb = True
        self.damage = 0
        bullets.add(self)
        
    def update(self):
        self.rect.y += self.speedy
        self.rect.x += self.speedx
        if self.rect.bottom < 0 or self.rect.left < 0 or self.rect.right > WIDTH:
            self.kill()

class AoEExplosion(pygame.sprite.Sprite):
    def __init__(self, center, level):
        super().__init__()
        self.radius = 60 + level * 20
        self.damage = 1.0 + level * 0.5
        self.image = pygame.Surface((self.radius*2, self.radius*2), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.center = center
        self.timer = pygame.time.get_ticks()
        self.duration = 300
        self.hit_enemies = set()

    def update(self):
        now = pygame.time.get_ticks()
        progress = (now - self.timer) / self.duration
        if progress >= 1.0:
            self.kill()
            return
            
        current_radius = int(self.radius * progress)
        if current_radius < 1: current_radius = 1
        self.image.fill((0,0,0,0))
        center_pos = (self.radius, self.radius)
        pygame.draw.circle(self.image, (255, 50, 0, int(255*(1-progress))), center_pos, current_radius)
        pygame.draw.circle(self.image, (255, 200, 0, int(255*(1-progress))), center_pos, int(current_radius*0.7))
        
        for enemy in chickens:
            if enemy not in self.hit_enemies:
                dist = math.hypot(enemy.rect.centerx - self.rect.centerx, enemy.rect.centery - self.rect.centery)
                if dist < current_radius + enemy.rect.width/2:
                    enemy.hp -= self.damage
                    self.hit_enemies.add(enemy)
                    if isinstance(enemy, Boss) and boss_hit_snd: boss_hit_snd.play()

class Explosion(pygame.sprite.Sprite):
    def __init__(self, center, size="small"):
        super().__init__()
        self.size = size
        dim = 40 if size == "small" else 100
        self.image = pygame.Surface((dim, dim), pygame.SRCALPHA)
        self.rect = self.image.get_rect()
        self.rect.center = center
        self.timer = pygame.time.get_ticks()
        self.duration = 300 # ms
        self.max_radius = (dim // 2) - 2

    def update(self):
        now = pygame.time.get_ticks()
        progress = (now - self.timer) / self.duration
        if progress >= 1.0:
            self.kill()
        else:
            self.image.fill((0,0,0,0))
            radius = int(self.max_radius * progress)
            if radius < 1: radius = 1
            alpha = int(255 * (1 - progress))
            center_pos = (self.image.get_width()//2, self.image.get_height()//2)
            pygame.draw.circle(self.image, (255, 100, 0, alpha), center_pos, radius)
            if radius > 4:
                pygame.draw.circle(self.image, (255, 200, 0, alpha), center_pos, radius - 4)

class Egg(pygame.sprite.Sprite):
    def __init__(self, x, y, is_boss=False):
        super().__init__()
        self.is_boss = is_boss
        self.image = boss_egg_img if is_boss else egg_img
        self.rect = self.image.get_rect()
        self.rect.top = y
        self.rect.centerx = x
        self.speedy = 5 if is_boss else 3
        enemy_bullets.add(self)

    def update(self):
        self.rect.y += self.speedy
        if self.rect.top > HEIGHT:
            self.kill()

class Powerup(pygame.sprite.Sprite):
    def __init__(self, center, type_name):
        super().__init__()
        self.type_name = type_name # "upgrade", "laser", "plasma", "missile"
        self.image = powerup_imgs[type_name]
        self.rect = self.image.get_rect()
        self.rect.center = center
        self.speedy = 3
        powerups.add(self)

    def update(self):
        self.rect.y += self.speedy
        if self.rect.top > HEIGHT:
            self.kill()

class Chicken(pygame.sprite.Sprite):
    def __init__(self, target_pos, start_pos, level, delay=0):
        super().__init__()
        self.image = chicken_img
        self.rect = self.image.get_rect()
        self.rect.center = start_pos
        self.target_pos = target_pos
        
        self.hp = 2.0 + (level * 1.5) # Máu tăng theo level
        self.max_hp = self.hp
        
        self.state = "WAITING"
        self.spawn_time = pygame.time.get_ticks() + delay
        self.speed = 7
        self.wobble_offset = random.uniform(0, math.pi * 2)
        
        self.last_shot = pygame.time.get_ticks()
        self.shoot_delay = random.randrange(5000, 12000)
        chickens.add(self)

    def update(self):
        now = pygame.time.get_ticks()
        if self.state == "WAITING":
            if now > self.spawn_time: self.state = "FLYING_IN"
        elif self.state == "FLYING_IN":
            dx = self.target_pos[0] - self.rect.centerx
            dy = self.target_pos[1] - self.rect.centery
            dist = math.hypot(dx, dy)
            if dist < self.speed:
                self.rect.center = self.target_pos
                self.state = "FORMATION"
            else:
                self.rect.centerx += dx / dist * self.speed
                self.rect.centery += dy / dist * self.speed
        elif self.state == "FORMATION":
            time_sec = now / 1000.0
            self.rect.centerx = self.target_pos[0] + math.sin(time_sec * 3 + self.wobble_offset) * 30
            self.rect.centery = self.target_pos[1] + math.cos(time_sec * 2 + self.wobble_offset) * 15
            
            if now - self.last_shot > self.shoot_delay:
                self.last_shot = now
                all_sprites.add(Egg(self.rect.centerx, self.rect.bottom))
                
    def draw_hp(self, surface):
        if self.hp < self.max_hp:
            draw_hp_bar(surface, self.rect.x, self.rect.top - 10, self.hp, self.max_hp, self.rect.width, 5, GREEN)

class Boss(pygame.sprite.Sprite):
    def __init__(self, level):
        super().__init__()
        self.image = boss_img
        self.rect = self.image.get_rect()
        self.rect.center = (WIDTH // 2, -100)
        
        self.hp = 80.0 + (level * 40.0) # Máu Boss cao và tăng dần
        self.max_hp = self.hp
        
        self.state = "FLYING_IN"
        self.last_shot = pygame.time.get_ticks()
        self.shoot_delay = max(500, 1500 - level * 100)
        
        self.move_speed = 3
        self.direction = 1
        chickens.add(self)

    def update(self):
        now = pygame.time.get_ticks()
        if self.state == "FLYING_IN":
            self.rect.y += 2
            if self.rect.top > 20:
                self.state = "FIGHTING"
        elif self.state == "FIGHTING":
            self.rect.x += self.move_speed * self.direction
            if self.rect.right > WIDTH - 20 or self.rect.left < 20:
                self.direction *= -1
                
            if now - self.last_shot > self.shoot_delay:
                self.last_shot = now
                # Bắn 3 trứng bự
                all_sprites.add(Egg(self.rect.centerx, self.rect.bottom, is_boss=True))
                all_sprites.add(Egg(self.rect.left + 30, self.rect.bottom - 20, is_boss=True))
                all_sprites.add(Egg(self.rect.right - 30, self.rect.bottom - 20, is_boss=True))
                
    def draw_hp(self, surface):
        draw_hp_bar(surface, 150, 20, self.hp, self.max_hp, WIDTH - 300, 20, RED)
        draw_text(surface, f"BOSS HP: {int(self.hp)}/{int(self.max_hp)}", 20, WIDTH // 2, 45, WHITE)

class Star:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.speed = random.uniform(1.0, 4.0)
        c = random.randint(150, 255)
        self.color = (c, c, c)
        self.size = random.randint(1, 3)

    def update(self):
        self.y += self.speed
        if self.y > HEIGHT:
            self.y = 0
            self.x = random.randint(0, WIDTH)

    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), self.size)

# --- Game Controller ---
class GameController:
    def __init__(self):
        self.level = 1
        self.wave = 1
        self.max_waves = 3 # Wave 3 is Boss
        self.state = "START_WAVE"
        self.timer = 0
        self.formations = ["rectangle", "triangle", "circle"]

    def get_formation_positions(self, formation_type, center_x, center_y):
        positions = []
        if formation_type == "rectangle":
            for row in range(3):
                for col in range(6):
                    x = center_x - 175 + col * 70
                    y = center_y - 60 + row * 60
                    positions.append((x, y))
        elif formation_type == "circle":
            radius = 160
            for i in range(12):
                angle = math.radians(i * 30)
                positions.append((center_x + radius * math.cos(angle), center_y + radius * math.sin(angle)))
            positions.append((center_x, center_y))
        elif formation_type == "triangle":
            rows = 4
            for row in range(rows):
                count = row * 2 + 1
                for i in range(count):
                    x = center_x - (count - 1) * 35 + i * 70
                    y = center_y - 80 + row * 60
                    positions.append((x, y))
        return positions

    def spawn_wave(self):
        if self.wave == 3: # Wave Boss
            boss = Boss(self.level)
            all_sprites.add(boss)
        else:
            formation_type = self.formations[(self.wave - 1) % len(self.formations)]
            positions = self.get_formation_positions(formation_type, WIDTH // 2, HEIGHT // 3)
            
            for i, pos in enumerate(positions):
                start_x = -100 if pos[0] < WIDTH//2 else WIDTH + 100
                start_y = random.randint(-50, 100)
                c = Chicken(target_pos=pos, start_pos=(start_x, start_y), level=self.level, delay=i * 50)
                all_sprites.add(c)

    def update(self):
        global game_over
        if self.state == "START_WAVE":
            self.spawn_wave()
            self.state = "PLAYING"
            
        elif self.state == "PLAYING":
            if len(chickens) == 0:
                self.timer = pygame.time.get_ticks()
                if self.wave >= self.max_waves:
                    self.state = "LEVEL_CLEAR"
                else:
                    self.state = "WAVE_CLEAR"
                    
        elif self.state == "WAVE_CLEAR":
            if pygame.time.get_ticks() - self.timer > 2000:
                self.wave += 1
                self.state = "START_WAVE"
                
        elif self.state == "LEVEL_CLEAR":
            if pygame.time.get_ticks() - self.timer > 3000:
                self.level += 1
                self.wave = 1
                self.state = "START_WAVE"

    def draw_ui(self, surface):
        if self.state == "WAVE_CLEAR":
            draw_text(surface, f"ĐỢT {self.wave} HOÀN THÀNH!", 50, WIDTH // 2, HEIGHT // 2 - 50, YELLOW)
        elif self.state == "LEVEL_CLEAR":
            draw_text(surface, f"MÀN {self.level} HOÀN THÀNH!", 60, WIDTH // 2, HEIGHT // 2 - 60, GREEN)
            draw_text(surface, "Chuẩn bị màn tiếp theo...", 30, WIDTH // 2, HEIGHT // 2 + 10, WHITE)

all_sprites = pygame.sprite.Group()
chickens = pygame.sprite.Group()
bullets = pygame.sprite.Group()
enemy_bullets = pygame.sprite.Group()
powerups = pygame.sprite.Group()
stars = [Star() for _ in range(150)]

player = Player()
all_sprites.add(player)
game_ctrl = GameController()

score = 0
lives = 3
clock = pygame.time.Clock()
game_over = False
running = True

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        all_sprites.update()
        for star in stars: star.update()
        game_ctrl.update()

        # Đạn trúng gà
        hits = pygame.sprite.groupcollide(chickens, bullets, False, False)
        for enemy, bullet_list in hits.items():
            for b in bullet_list:
                if getattr(b, 'is_bomb', False):
                    all_sprites.add(AoEExplosion(b.rect.center, b.level))
                    b.kill()
                else:
                    enemy.hp -= b.damage
                    b.kill()
                    if isinstance(enemy, Boss) and boss_hit_snd:
                        boss_hit_snd.play()
                        
        # Kiểm tra gà chết (Tách biệt khỏi vòng lặp đạn để tính cả sát thương diện rộng và sét)
        for enemy in list(chickens):
            if enemy.hp <= 0:
                score += 50 if isinstance(enemy, Boss) else 10
                if explosion_snd: explosion_snd.play()
                
                # Tỉ lệ rớt đồ (Boss rớt 100%, Gà rớt 15%)
                if isinstance(enemy, Boss) or random.random() < 0.15:
                    ptype = random.choices(["upgrade", "laser", "fire", "lightning", "explosive"], weights=[60, 10, 10, 10, 10])[0]
                    all_sprites.add(Powerup(enemy.rect.center, ptype))
                    
                enemy.kill()

        # Ăn vật phẩm
        hits = pygame.sprite.spritecollide(player, powerups, True)
        for hit in hits:
            if powerup_snd: powerup_snd.play()
            if hit.type_name == "upgrade":
                if player.gun_level < 4:
                    player.gun_level += 1
            else:
                if player.gun_type != hit.type_name:
                    player.gun_type = hit.type_name # Đổi súng, giữ level

        # Trúng đạn hoặc đụng gà
        if pygame.time.get_ticks() > player.invulnerable_until:
            hits = pygame.sprite.spritecollide(player, chickens, False)
            egg_hits = pygame.sprite.spritecollide(player, enemy_bullets, True)
            
            damage_taken = 0
            if egg_hits:
                damage_taken += 2 * len(egg_hits)
                for egg in egg_hits:
                    all_sprites.add(Explosion(egg.rect.center, "small"))
            if hits:
                damage_taken += 5
                
            if damage_taken > 0:
                player.hp -= damage_taken
                if explosion_snd: explosion_snd.play()
                
                if player.hp <= 0:
                    lives -= 1
                    all_sprites.add(Explosion(player.rect.center, "large"))
                    player.hp = player.max_hp
                    player.gun_level = max(1, player.gun_level - 1)
                    player.rect.centerx = WIDTH // 2
                    player.rect.bottom = HEIGHT - 20
                    player.invulnerable_until = pygame.time.get_ticks() + 3000
                        
                    if lives <= 0:
                        game_over = True

    # --- Render ---
    screen.fill(BLACK)
    for star in stars: star.draw(screen)
    all_sprites.draw(screen)
    
    # Vẽ HP bar cho địch
    for enemy in chickens:
        if hasattr(enemy, 'draw_hp'):
            enemy.draw_hp(screen)

    # UI
    draw_text(screen, f"Điểm: {score}", 24, WIDTH // 2, 10)
    draw_text(screen, f"Mạng: {lives}", 24, WIDTH - 50, 10)
    draw_text(screen, f"Súng: {player.gun_type.upper()} Lvl {player.gun_level}", 24, 120, 10, CYAN)
    draw_text(screen, f"Màn: {game_ctrl.level} - Đợt: {game_ctrl.wave}/{game_ctrl.max_waves}", 24, WIDTH // 2, HEIGHT - 30, (200, 200, 255))
    player.draw_hp(screen)
    
    if not game_over: game_ctrl.draw_ui(screen)

    if game_over:
        draw_text(screen, "GAME OVER", 74, WIDTH // 2, HEIGHT // 3, RED)
        draw_text(screen, f"Điểm của bạn: {score}", 40, WIDTH // 2, HEIGHT // 2 - 20, YELLOW)
        draw_text(screen, "Nhấn 'R' để chơi lại", 30, WIDTH // 2, HEIGHT // 2 + 40)
        keystate = pygame.key.get_pressed()
        if keystate[pygame.K_r]:
            game_over = False
            score = 0
            lives = 3
            player.gun_level = 1
            player.gun_type = "laser"
            player.hp = player.max_hp
            player.invulnerable_until = 0
            game_ctrl = GameController()
            for sprite in all_sprites: sprite.kill()
            player = Player()
            all_sprites.add(player)

    pygame.display.flip()

pygame.quit()
