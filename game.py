
import math
import random
from pgzero.rect import Rect




MENU = 0
PLAYING = 1
CAUGHT = 2
GAME_OVER = 3
VICTORY = 4
LEVEL_START = 5
VICTORY = 3




class SpriteAnimation:
    
    def __init__(self, frames, frame_duration=0.2):
        self.frames = frames
        self.frame_duration = frame_duration
        self.current_frame = 0
        self.time_elapsed = 0.0
        
    def update(self, dt):
        self.time_elapsed += dt
        if self.time_elapsed >= self.frame_duration:
            self.time_elapsed = 0.0
            self.current_frame = (self.current_frame + 1) % len(self.frames)
    
    def get_current_frame(self):
        return self.frames[self.current_frame]
    
    def reset(self):
        self.current_frame = 0
        self.time_elapsed = 0.0


class Character:
    
    def __init__(self, x, y, speed, size=32):
        """
        Initialize character.
        
        Args:
            x: Initial x position
            y: Initial y position
            speed: Movement speed
            size: Character size (width and height)
        """
        self.x = x
        self.y = y
        self.speed = speed
        self.size = size
        self.target_x = x
        self.target_y = y
        self.is_moving = False
        self.direction = 0
        

        self.idle_animation = None
        self.walk_animation = None
        self.current_animation = None
        
    def set_position(self, x, y):
        """Set character position."""
        self.x = x
        self.y = y
        self.target_x = x
        self.target_y = y
        self.is_moving = False
        
    def move_to(self, x, y):
        """Set target position for movement."""
        self.target_x = x
        self.target_y = y
        self.is_moving = True
        
    def update(self, dt):
        """Update character position and animation."""
        if self.is_moving:
            dx = self.target_x - self.x
            dy = self.target_y - self.y
            distance = math.sqrt(dx * dx + dy * dy)
            
            if distance < self.speed * dt:
                self.x = self.target_x
                self.y = self.target_y
                self.is_moving = False
            else:
                self.x += (dx / distance) * self.speed * dt
                self.y += (dy / distance) * self.speed * dt
                self.direction = math.atan2(dy, dx)
            
            if self.walk_animation:
                self.current_animation = self.walk_animation
        else:
            if self.idle_animation:
                self.current_animation = self.idle_animation
        
        if self.current_animation:
            self.current_animation.update(dt)
    
    def get_rect(self):
        """Get collision rectangle."""
        return Rect((self.x - self.size // 2, self.y - self.size // 2), 
                   (self.size, self.size))
    
    def draw(self, screen):
        """Draw character on screen."""
        base_color = self.get_color()
        frame = 0
        
        if self.current_animation:
            frame = self.current_animation.get_current_frame()
        

        screen.draw.filled_circle((self.x, self.y), self.size // 2, base_color)
        

        if self.is_moving and self.walk_animation:

            offset = (frame % 3 - 1) * 3
            leg_color = tuple(max(0, min(255, c - 30)) for c in base_color)
            

            leg_size = self.size // 4
            leg_angle = self.direction
            

            perp_angle = leg_angle + math.pi / 2
            leg_x1 = self.x + math.cos(perp_angle) * (self.size // 3) + math.cos(leg_angle) * offset
            leg_y1 = self.y + math.sin(perp_angle) * (self.size // 3) + math.sin(leg_angle) * offset
            leg_x2 = self.x - math.cos(perp_angle) * (self.size // 3) + math.cos(leg_angle) * offset
            leg_y2 = self.y - math.sin(perp_angle) * (self.size // 3) + math.sin(leg_angle) * offset
            
            screen.draw.filled_circle((int(leg_x1), int(leg_y1)), leg_size, leg_color)
            screen.draw.filled_circle((int(leg_x2), int(leg_y2)), leg_size, leg_color)
            

            front_x = self.x + math.cos(leg_angle) * (self.size // 2 + 5)
            front_y = self.y + math.sin(leg_angle) * (self.size // 2 + 5)
            screen.draw.filled_circle((int(front_x), int(front_y)), 4, 
                                     tuple(min(255, c + 50) for c in base_color))
        else:

            breath_offset = math.sin(frame * 0.5) * 1
            eye_size = 3 + int(breath_offset)
            eye_color = (255, 255, 255)
            

            eye_x1 = self.x - self.size // 4
            eye_x2 = self.x + self.size // 4
            eye_y = self.y - self.size // 6
            
            screen.draw.filled_circle((int(eye_x1), int(eye_y)), eye_size, eye_color)
            screen.draw.filled_circle((int(eye_x2), int(eye_y)), eye_size, eye_color)
    
    def get_color(self):
        """Get character color (override in subclasses)."""
        return (255, 255, 255)


class Hero(Character):
    
    def __init__(self, x, y):
        super().__init__(x, y, speed=150, size=32)
        

        self.idle_animation = SpriteAnimation([0, 1, 2, 1], frame_duration=0.3)
        self.walk_animation = SpriteAnimation([3, 4, 5, 6, 7, 8], frame_duration=0.15)
        self.current_animation = self.idle_animation
        
    def get_color(self):
        return (100, 150, 255)


class Enemy(Character):
    """Enemy character that moves in its territory or chases the hero."""
    
    def __init__(self, x, y, territory_radius=100, movement_mode='territory', chase_speed=100):
        """
        Initialize enemy.
        
        Args:
            x: Initial x position
            y: Initial y position
            territory_radius: Radius of movement territory (None for free movement)
            movement_mode: 'territory', 'free', or 'chase'
            chase_speed: Speed when chasing (only for chase mode)
        """
        base_speed = 80 if movement_mode != 'chase' else chase_speed
        super().__init__(x, y, speed=base_speed, size=28)
        self.territory_center_x = x
        self.territory_center_y = y
        self.territory_radius = territory_radius
        self.movement_mode = movement_mode
        self.patrol_target_x = x
        self.patrol_target_y = y
        self.patrol_timer = 0.0
        self.patrol_delay = 2.0
        self.hero_target = None
        

        self.idle_animation = SpriteAnimation([0, 1, 0, 1], frame_duration=0.4)
        self.walk_animation = SpriteAnimation([2, 3, 4, 3], frame_duration=0.2)
        self.current_animation = self.idle_animation
        
    def set_hero_target(self, hero):
        self.hero_target = hero
    
    def update(self, dt, hero=None, safe_zone=None):
        if self.movement_mode == 'chase' and hero:

            if safe_zone and safe_zone.contains_point(hero.x, hero.y):

                if not self.is_moving:

                    angle = random.uniform(0, 2 * math.pi)
                    distance = safe_zone.width // 2 + 100
                    self.patrol_target_x = safe_zone.x + math.cos(angle) * distance
                    self.patrol_target_y = safe_zone.y + math.sin(angle) * distance

                    if safe_zone.contains_point(self.patrol_target_x, self.patrol_target_y):

                        self.patrol_target_x = safe_zone.x + math.cos(angle) * (distance + 50)
                        self.patrol_target_y = safe_zone.y + math.sin(angle) * (distance + 50)
                    self.move_to(self.patrol_target_x, self.patrol_target_y)
            else:


                target_x, target_y = hero.x, hero.y
                if safe_zone and safe_zone.contains_point(target_x, target_y):

                    dx = target_x - safe_zone.x
                    dy = target_y - safe_zone.y
                    distance = math.sqrt(dx * dx + dy * dy)
                    if distance > 0:

                        edge_distance = safe_zone.width // 2 + 10
                        target_x = safe_zone.x + (dx / distance) * edge_distance
                        target_y = safe_zone.y + (dy / distance) * edge_distance
                self.move_to(target_x, target_y)
        elif self.movement_mode == 'free':

            self.patrol_timer += dt
            if not self.is_moving or self.patrol_timer >= self.patrol_delay:
                self.choose_free_target(safe_zone)
                self.patrol_timer = 0.0
        else:

            self.patrol_timer += dt
            if not self.is_moving or self.patrol_timer >= self.patrol_delay:
                self.choose_patrol_target()
                self.patrol_timer = 0.0
        
        super().update(dt)
    
    def choose_patrol_target(self):
        if self.territory_radius:
            angle = random.uniform(0, 2 * math.pi)
            distance = random.uniform(0, self.territory_radius)
            self.patrol_target_x = self.territory_center_x + math.cos(angle) * distance
            self.patrol_target_y = self.territory_center_y + math.sin(angle) * distance
            self.move_to(self.patrol_target_x, self.patrol_target_y)
    
    def choose_free_target(self, safe_zone=None):
        max_attempts = 10
        for _ in range(max_attempts):
            self.patrol_target_x = random.uniform(50, WIDTH - 50)
            self.patrol_target_y = random.uniform(50, HEIGHT - 50)

            if safe_zone and safe_zone.contains_point(self.patrol_target_x, self.patrol_target_y):
                continue
            self.move_to(self.patrol_target_x, self.patrol_target_y)
            return

        if safe_zone:
            angle = random.uniform(0, 2 * math.pi)
            distance = safe_zone.width // 2 + 150
            self.patrol_target_x = safe_zone.x + math.cos(angle) * distance
            self.patrol_target_y = safe_zone.y + math.sin(angle) * distance
        else:
            self.patrol_target_x = random.uniform(50, WIDTH - 50)
            self.patrol_target_y = random.uniform(50, HEIGHT - 50)
        self.move_to(self.patrol_target_x, self.patrol_target_y)
    
    def get_color(self):
        if self.movement_mode == 'chase':
            return (255, 0, 255)
        return (255, 100, 100)


class CollectibleItem:
    
    def __init__(self, x, y, item_type, name):
        self.x = x
        self.y = y
        self.item_type = item_type
        self.name = name
        self.size = 20
        self.collected = False
        self.pulse_time = 0.0
        
    def update(self, dt):
        if not self.collected:
            self.pulse_time += dt
    
    def get_rect(self):
        return Rect((self.x - self.size // 2, self.y - self.size // 2), 
                   (self.size, self.size))
    
    def check_collection(self, hero_rect, can_collect=True):
        if not self.collected and can_collect and self.get_rect().colliderect(hero_rect):
            self.collected = True
            return True
        return False
    
    def draw(self, screen):
        if not self.collected:

            pulse = int(math.sin(self.pulse_time * 3) * 3) + self.size
            color = self.get_color()
            screen.draw.filled_circle((self.x, self.y), pulse // 2, color)
            screen.draw.filled_circle((self.x, self.y), (pulse - 4) // 2, 
                                    (255, 255, 255))
            

            text_width = len(self.name) * 6
            screen.draw.text(self.name, 
                           (self.x - text_width // 2, self.y - self.size - 20),
                           color=(255, 255, 255), fontsize=14)
    
    def get_color(self):
        colors = {
            'key': (255, 215, 0),
            'gem': (0, 191, 255),
            'scroll': (255, 255, 255),
            'coin': (255, 215, 0),
        }
        return colors.get(self.item_type, (255, 255, 255))


class SafeZone:
    
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.rect = Rect((x - width // 2, y - height // 2), (width, height))
    
    def contains_point(self, x, y):
        return self.rect.collidepoint((x, y))
    
    def contains_rect(self, rect):

        corners = [
            (rect.x, rect.y),
            (rect.x + rect.width, rect.y),
            (rect.x, rect.y + rect.height),
            (rect.x + rect.width, rect.y + rect.height)
        ]
        for corner in corners:
            if self.rect.collidepoint(corner):
                return True
        return False
    
    def draw(self, screen):

        border_color = (100, 200, 100)
        fill_color = (50, 150, 50)
        

        screen.draw.filled_rect(self.rect, fill_color)

        screen.draw.rect(self.rect, border_color)
        

        screen.draw.text("SAFE ZONE", 
                        (self.x - 50, self.y - 10),
                        color=(255, 255, 255), fontsize=16)


class InteractiveObject:
    
    def __init__(self, x, y, obj_type, name, required_item=None):
        self.x = x
        self.y = y
        self.obj_type = obj_type
        self.name = name
        self.required_item = required_item
        self.size = 30
        self.activated = False
        
    def get_rect(self):
        return Rect((self.x - self.size // 2, self.y - self.size // 2), 
                   (self.size, self.size))
    
    def can_interact(self, inventory):
        if self.activated:
            return False
        if self.required_item is None:
            return True
        return self.required_item in inventory
    
    def interact(self, inventory):
        if self.can_interact(inventory):
            self.activated = True
            if self.required_item and self.required_item in inventory:
                inventory.remove(self.required_item)
            return True
        return False
    
    def draw(self, screen):
        if not self.activated:
            color = self.get_color()
            screen.draw.filled_rect(
                Rect((self.x - self.size // 2, self.y - self.size // 2), 
                    (self.size, self.size)), 
                color
            )

            if self.required_item:
                screen.draw.filled_circle((self.x, self.y - self.size // 2 - 5), 
                                       5, (255, 0, 0))
            

            text_width = len(self.name) * 6
            screen.draw.text(self.name, 
                           (self.x - text_width // 2, self.y - self.size - 20),
                           color=(255, 255, 255), fontsize=14)
    
    def get_color(self):
        colors = {
            'door': (139, 69, 19),
            'chest': (184, 134, 11),
            'altar': (128, 128, 128),
            'portal': (138, 43, 226),
        }
        return colors.get(self.obj_type, (100, 100, 100))


class Mission:
    
    def __init__(self, name, description, objectives):
        self.name = name
        self.description = description
        self.objectives = objectives
        self.completed = False
        self.progress = {}
        

        for i, obj in enumerate(self.objectives):
            self.progress[i] = False
    
    def check_objective(self, objective_index, game_state):
        if objective_index >= len(self.objectives):
            return False
        
        obj = self.objectives[objective_index]
        obj_type = obj['type']
        target = obj.get('target', None)
        
        if obj_type == 'collect':

            for item in game_state.get('items', []):
                if item.item_type == target and item.collected:
                    return True
        elif obj_type == 'interact':

            for obj_interactive in game_state.get('interactive_objects', []):
                if obj_interactive.obj_type == target and obj_interactive.activated:
                    return True
        elif obj_type == 'reach':

            hero = game_state.get('hero')
            if hero:
                dx = hero.x - target[0]
                dy = hero.y - target[1]
                distance = math.sqrt(dx * dx + dy * dy)
                return distance < 30
        
        return False
    
    def update(self, game_state):
        if self.completed:
            return
        
        all_completed = True
        for i, obj in enumerate(self.objectives):
            if self.check_objective(i, game_state):
                self.progress[i] = True
            else:
                all_completed = False
        
        self.completed = all_completed
    
    def get_status_text(self):
        status = f"{self.name}: {self.description}\n"
        for i, obj in enumerate(self.objectives):
            check = "✓" if self.progress[i] else "○"
            status += f"  {check} {obj.get('description', obj['type'])}\n"
        return status


class Button:
    
    def __init__(self, x, y, width, height, text, action):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.text = text
        self.action = action
        self.rect = Rect((x - width // 2, y - height // 2), (width, height))
        self.hovered = False
        
    def check_click(self, pos):
        if self.rect.collidepoint(pos):
            self.action()
            return True
        return False
    
    def check_hover(self, pos):
        self.hovered = self.rect.collidepoint(pos)
    
    def draw(self, screen):
        color = (150, 150, 200) if self.hovered else (100, 100, 150)
        screen.draw.filled_rect(self.rect, color)
        screen.draw.rect(self.rect, (255, 255, 255))
        

        text_width = len(self.text) * 8
        screen.draw.text(self.text, 
                        (self.x - text_width // 2, self.y - 8),
                        color=(255, 255, 255), fontsize=24)


class Game:
    
    def __init__(self):
        self.state = MENU
        self.hero = None
        self.enemies = []
        self.buttons = []
        self.sound_enabled = True
        

        self.inventory = []
        self.items = []
        self.interactive_objects = []
        self.missions = []
        self.current_mission_index = 0
        

        self.current_level = 1
        self.background_color = (50, 50, 50)
        self.chaser_enemy = None
        self.safe_zone = None
        self.game_over_button = None
        self.game_over_restart_button = None
        

        self.caught_timer = 0.0
        self.caught_position = None
        self.hero_blink_timer = 0.0
        

        self.level_start_timer = 0.0
        
        self.setup_menu()
        

        try:
            if not self.sound_enabled:
                sounds.stop()
        except Exception as e:
            print(f"Music error: {e}")
            pass
        
    def setup_menu(self):
        center_x = WIDTH // 2
        button_y_start = 350
        button_spacing = 80
        
        self.buttons = [
            Button(center_x, button_y_start, 200, 50, "Start Game", 
                  self.start_game),
            Button(center_x, button_y_start + button_spacing * 2, 200, 50, 
                  "Exit", self.exit_game)
        ]
        

        self.sound_switch_x = center_x
        self.sound_switch_y = button_y_start + button_spacing
    
    def start_game(self):
        self.current_level = 1
        self.load_level(1)
    
    def load_level(self, level):
        self.inventory = []
        self.current_mission_index = 0
        self.chaser_enemy = None
        

        safe_zone_size = 120
        safe_zone_x = safe_zone_size // 2 + 50
        safe_zone_y = HEIGHT // 2
        self.safe_zone = SafeZone(safe_zone_x, safe_zone_y, safe_zone_size, safe_zone_size)
        

        self.hero = Hero(safe_zone_x, safe_zone_y)
        
        if level == 1:
            self.load_level_1()
            self.state = PLAYING
        elif level == 2:
            self.load_level_2()

            self.state = LEVEL_START
            self.level_start_timer = 0.0
        

        chaser_x = safe_zone_x + safe_zone_size // 2 + 150
        chaser_y = safe_zone_y
        self.chaser_enemy = Enemy(chaser_x, chaser_y, territory_radius=None, 
                                 movement_mode='chase', chase_speed=110)
        self.chaser_enemy.set_hero_target(self.hero)
        
 

    def load_level_1(self):
        self.current_level = 1
        self.background_color = (50, 50, 50)
        

        self.enemies = [
            Enemy(200, 200, territory_radius=80, movement_mode='territory'),
            Enemy(600, 300, territory_radius=100, movement_mode='territory'),
            Enemy(400, 500, territory_radius=90, movement_mode='territory'),
            Enemy(150, 450, territory_radius=70, movement_mode='territory'),
        ]
        

        safe_margin = 150
        item_positions = []
        for _ in range(4):
            attempts = 0
            while attempts < 50:
                x = random.uniform(safe_margin, WIDTH - safe_margin)
                y = random.uniform(safe_margin, HEIGHT - safe_margin)

                if self.safe_zone:
                    dist_to_safe = math.sqrt((x - self.safe_zone.x)**2 + (y - self.safe_zone.y)**2)
                    if dist_to_safe > self.safe_zone.width // 2 + 80:
                        item_positions.append((x, y))
                        break
                attempts += 1
            if attempts >= 50:

                item_positions.append((random.uniform(200, WIDTH - 200), 
                                     random.uniform(200, HEIGHT - 200)))
        
        self.items = [
            CollectibleItem(item_positions[0][0], item_positions[0][1], 'key', 'Chave Dourada'),
            CollectibleItem(item_positions[1][0], item_positions[1][1], 'gem', 'Gema Azul'),
            CollectibleItem(item_positions[2][0], item_positions[2][1], 'scroll', 'Pergaminho Antigo'),
            CollectibleItem(item_positions[3][0], item_positions[3][1], 'coin', 'Tesouro'),
        ]
        

        self.interactive_objects = [
            InteractiveObject(100, 500, 'chest', 'Bau do Tesouro', 'key'),
            InteractiveObject(750, 100, 'door', 'Porta Antiga', 'gem'),
            InteractiveObject(400, 200, 'altar', 'Altar Sagrado', 'scroll'),
            InteractiveObject(700, 400, 'portal', 'Portal de Nivel', None),
        ]
        

        self.missions = [
            Mission(
                "Missao 1: Encontrar a Chave Dourada",
                "Colete a chave dourada para abrir o bau do tesouro",
                [
                    {'type': 'collect', 'target': 'key', 'description': 'Coletar a Chave Dourada'}
                ]
            ),
            Mission(
                "Missao 2: Abrir o Bau do Tesouro",
                "Use a chave para abrir o bau do tesouro",
                [
                    {'type': 'interact', 'target': 'chest', 'description': 'Abrir o Bau do Tesouro'}
                ]
            ),
            Mission(
                "Missao 3: Coletar a Gema Azul",
                "Encontre e colete a gema azul",
                [
                    {'type': 'collect', 'target': 'gem', 'description': 'Coletar a Gema Azul'}
                ]
            ),
            Mission(
                "Missao 4: Desbloquear a Porta Antiga",
                "Use a gema para desbloquear a porta antiga",
                [
                    {'type': 'interact', 'target': 'door', 'description': 'Desbloquear a Porta Antiga'}
                ]
            ),
            Mission(
                "Missao 5: Encontrar o Pergaminho Antigo",
                "Colete o pergaminho antigo",
                [
                    {'type': 'collect', 'target': 'scroll', 'description': 'Coletar o Pergaminho Antigo'}
                ]
            ),
            Mission(
                "Missao 6: Ativar o Altar Sagrado",
                "Coloque o pergaminho no altar sagrado",
                [
                    {'type': 'interact', 'target': 'altar', 'description': 'Ativar o Altar Sagrado'}
                ]
            ),
            Mission(
                "Missao Final: Alcancar o Portal de Nivel",
                "Complete todas as tarefas e alcance o portal para o proximo nivel",
                [
                    {'type': 'interact', 'target': 'portal', 'description': 'Entrar no Portal de Nivel'}
                ]
            ),
        ]
    
    def load_level_2(self):
        self.current_level = 2
        self.background_color = (30, 50, 70)
        

        self.enemies = [
            Enemy(150, 150, territory_radius=None, movement_mode='free'),
            Enemy(650, 200, territory_radius=None, movement_mode='free'),
            Enemy(300, 400, territory_radius=None, movement_mode='free'),
            Enemy(500, 300, territory_radius=None, movement_mode='free'),
            Enemy(100, 500, territory_radius=None, movement_mode='free'),
            Enemy(700, 550, territory_radius=None, movement_mode='free'),
        ]
        

        safe_margin = 150
        item_positions = []
        for _ in range(4):
            attempts = 0
            while attempts < 50:
                x = random.uniform(safe_margin, WIDTH - safe_margin)
                y = random.uniform(safe_margin, HEIGHT - safe_margin)

                if self.safe_zone:
                    dist_to_safe = math.sqrt((x - self.safe_zone.x)**2 + (y - self.safe_zone.y)**2)
                    if dist_to_safe > self.safe_zone.width // 2 + 80:
                        item_positions.append((x, y))
                        break
                attempts += 1
            if attempts >= 50:

                item_positions.append((random.uniform(200, WIDTH - 200), 
                                     random.uniform(200, HEIGHT - 200)))
        
        self.items = [
            CollectibleItem(item_positions[0][0], item_positions[0][1], 'key', 'Chave Dourada'),
            CollectibleItem(item_positions[1][0], item_positions[1][1], 'gem', 'Gema Azul'),
            CollectibleItem(item_positions[2][0], item_positions[2][1], 'scroll', 'Pergaminho Místico'),
            CollectibleItem(item_positions[3][0], item_positions[3][1], 'coin', 'Tesouro Antigo'),
        ]
        

        self.interactive_objects = [
            InteractiveObject(150, 300, 'chest', 'Bau Mistico', 'key'),
            InteractiveObject(750, 200, 'door', 'Porta de Cristal', 'gem'),
            InteractiveObject(400, 350, 'altar', 'Altar Sombrio', 'scroll'),
            InteractiveObject(400, 300, 'portal', 'Portal da Vitoria', None),
        ]
        

        self.missions = [
            Mission(
                "Missao 1: Encontrar a Chave Dourada",
                "Colete a chave dourada para abrir o bau mistico",
                [
                    {'type': 'collect', 'target': 'key', 'description': 'Coletar a Chave Dourada'}
                ]
            ),
            Mission(
                "Missao 2: Abrir o Bau Mistico",
                "Use a chave para abrir o bau mistico",
                [
                    {'type': 'interact', 'target': 'chest', 'description': 'Abrir o Bau Mistico'}
                ]
            ),
            Mission(
                "Missao 3: Coletar a Gema Azul",
                "Encontre e colete a Gema Azul",
                [
                    {'type': 'collect', 'target': 'gem', 'description': 'Coletar a Gema Azul'}
                ]
            ),
            Mission(
                "Missao 4: Desbloquear a Porta de Cristal",
                "Use a gema para desbloquear a porta de cristal",
                [
                    {'type': 'interact', 'target': 'door', 'description': 'Desbloquear a Porta de Cristal'}
                ]
            ),
            Mission(
                "Missao 5: Encontrar o Pergaminho Místico",
                "Colete o pergaminho mistico",
                [
                    {'type': 'collect', 'target': 'scroll', 'description': 'Coletar o Pergaminho Místico'}
                ]
            ),
            Mission(
                "Missao 6: Ativar o Altar Sombrio",
                "Coloque o pergaminho no altar sombrio",
                [
                    {'type': 'interact', 'target': 'altar', 'description': 'Ativar o Altar Sombrio'}
                ]
            ),
            Mission(
                "Missao Final: Alcancar o Portal da Vitoria",
                "Complete todas as tarefas e alcance o portal da vitoria",
                [
                    {'type': 'interact', 'target': 'portal', 'description': 'Entrar no Portal da Vitoria'}
                ]
            ),
        ]
    
    def toggle_sound(self):
        self.sound_enabled = not self.sound_enabled
        
        try:
            if not self.sound_enabled:
                sounds.stop()

        except Exception as e:
            print(f"Music error: {e}")
            pass
    
    def check_sound_switch_click(self, pos):
        switch_width = 200
        switch_height = 50
        switch_x = self.sound_switch_x - switch_width // 2
        switch_y = self.sound_switch_y - switch_height // 2
        

        if (switch_x <= pos[0] <= switch_x + switch_width and
            switch_y <= pos[1] <= switch_y + switch_height):
            self.toggle_sound()
            return True
        return False
    
    def exit_game(self):
        exit()
    
    def update(self, dt):

        if self.state == LEVEL_START:
            self.level_start_timer += dt

            if self.level_start_timer >= 3.0:
                self.state = PLAYING
        
        if self.state == PLAYING:
            if self.hero:
                self.hero.update(dt)
            

            for enemy in self.enemies:
                enemy.update(dt, self.hero, self.safe_zone)
                

                if (self.hero and 
                    self.state == PLAYING and
                    not self.safe_zone.contains_point(self.hero.x, self.hero.y) and
                    enemy.get_rect().colliderect(self.hero.get_rect())):

                    self.state = CAUGHT
                    self.caught_position = (self.hero.x, self.hero.y)
                    self.caught_timer = 0.0
                    self.hero_blink_timer = 0.0
                    try:
                        if self.sound_enabled:
                            sounds.losing.play()
                    except:
                        pass
            

            if self.chaser_enemy:
                self.chaser_enemy.update(dt, self.hero, self.safe_zone)

                if (self.hero and 
                    self.state == PLAYING and
                    not self.safe_zone.contains_point(self.hero.x, self.hero.y) and
                    self.chaser_enemy.get_rect().colliderect(self.hero.get_rect())):

                    self.state = CAUGHT
                    self.caught_position = (self.hero.x, self.hero.y)
                    self.caught_timer = 0.0
                    self.hero_blink_timer = 0.0
                    try:
                        if self.sound_enabled:
                            sounds.losing.play()
                    except:
                        pass
        

        if self.state == CAUGHT:
            self.caught_timer += dt
            self.hero_blink_timer += dt

            if self.caught_timer >= 3.0:
                self.state = GAME_OVER
        


        if self.state == PLAYING or self.state == CAUGHT:
            


            can_collect_item = None
            if self.current_mission_index < len(self.missions):
                current_mission = self.missions[self.current_mission_index]

                all_previous_completed = True
                for i in range(self.current_mission_index):
                    if not self.missions[i].completed:
                        all_previous_completed = False
                        break
                
                if all_previous_completed:
                    for obj in current_mission.objectives:
                        if obj['type'] == 'collect':
                            can_collect_item = obj.get('target')
                            break
            
            for item in self.items:
                item.update(dt)

                can_collect = (can_collect_item is not None and 
                             item.item_type == can_collect_item and
                             not item.collected)
                if self.hero and item.check_collection(self.hero.get_rect(), can_collect):
                    self.inventory.append(item.item_type)
                    try:
                        if self.sound_enabled:
                            sounds.coin.play()
                    except:
                        pass
            


            can_interact_object = None
            if self.current_mission_index < len(self.missions):
                current_mission = self.missions[self.current_mission_index]

                all_previous_completed = True
                for i in range(self.current_mission_index):
                    if not self.missions[i].completed:
                        all_previous_completed = False
                        break
                
                if all_previous_completed:
                    for obj_mission in current_mission.objectives:
                        if obj_mission['type'] == 'interact':
                            can_interact_object = obj_mission.get('target')
                            break
            
            if self.hero:
                hero_rect = self.hero.get_rect()
                for obj in self.interactive_objects:
                    if obj.get_rect().colliderect(hero_rect):

                        can_interact = (can_interact_object is not None and 
                                      obj.obj_type == can_interact_object and
                                      not obj.activated)
                        if can_interact and obj.can_interact(self.inventory):

                            obj.interact(self.inventory)
                            try:
                                if self.sound_enabled:
                                    sounds.treasure.play()
                            except:
                                pass
            

            game_state = {
                'hero': self.hero,
                'items': self.items,
                'interactive_objects': self.interactive_objects,
                'inventory': self.inventory
            }
            

            if self.current_mission_index < len(self.missions):
                current_mission = self.missions[self.current_mission_index]
                current_mission.update(game_state)
                

                if current_mission.completed:
                    self.current_mission_index += 1
                    

                    if self.current_mission_index >= len(self.missions):

                        if self.current_level == 1:
                            try:
                                if self.sound_enabled:
                                    sounds.bonus.play()
                            except:
                                pass
                            self.current_level = 2
                            self.load_level(2)
                        else:

                            self.state = VICTORY
                            try:
                                if self.sound_enabled:
                                    sounds.stop()
                            except:
                                pass
    
    def on_mouse_down(self, pos):
        if self.state == MENU:

            if self.check_sound_switch_click(pos):
                try:
                    if self.sound_enabled:
                        sounds.click.play()
                except:
                    pass
                return
            

            for button in self.buttons:
                if button.check_click(pos):
                    try:
                        if self.sound_enabled:
                            sounds.click.play()
                    except:
                        pass
                    break
        elif self.state == PLAYING:
            if self.hero:
                self.hero.move_to(pos[0], pos[1])
                try:
                    if self.sound_enabled:
                        sounds.step.play()
                except:
                    pass
        elif self.state == LEVEL_START:

            pass
        elif self.state == GAME_OVER:

            if hasattr(self, 'game_over_restart_button') and self.game_over_restart_button:
                if self.game_over_restart_button.check_click(pos):
                    return
            if hasattr(self, 'game_over_button') and self.game_over_button:
                self.game_over_button.check_click(pos)
        elif self.state == VICTORY:

            self.state = MENU
            self.hero = None
            self.enemies = []
            self.items = []
            self.interactive_objects = []
            self.inventory = []
            self.current_mission_index = 0
            self.current_level = 1
            self.chaser_enemy = None
            try:
                sounds.stop()
            except:
                pass
    
    def on_mouse_move(self, pos):
        """Handle mouse movement."""
        if self.state == MENU:
            for button in self.buttons:
                button.check_hover(pos)
    
    def draw(self, screen):
        """Draw game state."""
        screen.clear()
        
        if self.state == MENU:
            self.draw_menu(screen)
        elif self.state == PLAYING:
            self.draw_game(screen)
        elif self.state == LEVEL_START:
            self.draw_game(screen)
            self.draw_level_start(screen)
        elif self.state == CAUGHT:
            self.draw_game(screen)
        elif self.state == GAME_OVER:
            self.draw_game_over(screen)
        elif self.state == VICTORY:
            self.draw_victory(screen)
    
    def draw_menu(self, screen):
        screen.draw.text("Adventure Game", 
                        (WIDTH // 2 - 120, 50),
                        color=(255, 255, 255), fontsize=48)
        
        instructions_y = 120
        screen.draw.text("COMO JOGAR:", 
                        (WIDTH // 2 - 100, instructions_y),
                        color=(255, 255, 100), fontsize=24)
        instructions_y += 35
        
        instructions = [
            "Clique na tela para mover o heroi",
            "Complete as missoes na ordem",
            "Colete itens e use-os para interagir",
            "Evite os inimigos",
            "Fique na zona segura para descansar",
            "Colete tesouros em cada nivel",
        ]
        
        for instruction in instructions:
            screen.draw.text(instruction, 
                            (WIDTH // 2 - 180, instructions_y),
                            color=(200, 200, 200), fontsize=16)
            instructions_y += 25
        
        for button in self.buttons:
            button.draw(screen)
        

        self.draw_sound_switch(screen)
        

        screen.draw.text("Criado por Cleby Francisco", 
                        (10, HEIGHT - 25),
                        color=(150, 150, 150), fontsize=14)
    
    def draw_sound_switch(self, screen):
        switch_width = 200
        switch_height = 50
        switch_x = self.sound_switch_x - switch_width // 2
        switch_y = self.sound_switch_y - switch_height // 2
        

        if self.sound_enabled:

            switch_bg_color = (150, 150, 200)
        else:

            switch_bg_color = (100, 100, 150)
        
        switch_rect = Rect((switch_x, switch_y), (switch_width, switch_height))
        screen.draw.filled_rect(switch_rect, switch_bg_color)
        screen.draw.rect(switch_rect, (255, 255, 255))
        

        toggle_radius = 16
        padding = 8
        
        if self.sound_enabled:

            toggle_x = switch_x + switch_width - toggle_radius - padding
        else:

            toggle_x = switch_x + toggle_radius + padding
        
        toggle_y = switch_y + switch_height // 2
        

        screen.draw.filled_circle((toggle_x, toggle_y), toggle_radius, (255, 255, 255))
        

        label_text = "Som: ON" if self.sound_enabled else "Som: OFF"
        text_width = len(label_text) * 8
        screen.draw.text(label_text, 
                        (self.sound_switch_x - text_width // 2, switch_y + switch_height // 2 - 12),
                        color=(255, 255, 255), fontsize=24)
    
    def draw_game(self, screen):

        screen.fill(self.background_color)
        

        if self.safe_zone:
            self.safe_zone.draw(screen)
        

        for item in self.items:
            item.draw(screen)
        

        for obj in self.interactive_objects:
            obj.draw(screen)
        

        for enemy in self.enemies:
            enemy.draw(screen)
        

        if self.chaser_enemy:
            self.chaser_enemy.draw(screen)
        

        if self.hero:

            if self.state == CAUGHT:

                if int(self.hero_blink_timer * 10) % 2 == 0:
                    self.hero.draw(screen)
            else:
                self.hero.draw(screen)
            

            if self.hero.is_moving and self.state == PLAYING:

                screen.draw.filled_circle((self.hero.target_x, self.hero.target_y), 
                                        5, (100, 255, 100))
        

        if self.state == CAUGHT and self.caught_position:
            cx, cy = self.caught_position
            






            


            screen.draw.text("VOCE FOI CAPTURADO!", 
                           (WIDTH // 2 - 120, HEIGHT // 2 - 100),
                           color=(255, 100, 100), fontsize=36)
            

            time_left = 3.0 - self.caught_timer
            if time_left > 0:
                countdown_text = f"{int(time_left) + 1}"
                screen.draw.text(countdown_text, 
                               (WIDTH // 2 - 15, HEIGHT // 2 - 50),
                               color=(255, 255, 0), fontsize=48)
        

        screen.draw.text(f"Level {self.current_level}", (WIDTH - 100, HEIGHT - 30),
                        color=(255, 255, 255), fontsize=20)
        

        self.draw_mission_info(screen)
        

        self.draw_inventory(screen)

    
    def draw_mission_info(self, screen):
        """Draw current mission information."""
        if self.current_mission_index < len(self.missions):
            mission = self.missions[self.current_mission_index]
            y_pos = 10
            

            screen.draw.text(mission.name, (10, y_pos), 
                          color=(255, 255, 100), fontsize=20)
            y_pos += 25
            

            screen.draw.text(mission.description, (10, y_pos), 
                          color=(200, 200, 200), fontsize=16)
            y_pos += 20
            

            for i, obj in enumerate(mission.objectives):
                check = "✓" if mission.progress.get(i, False) else "○"
                color = (100, 255, 100) if mission.progress.get(i, False) else (200, 200, 200)
                screen.draw.text(f"  {check} {obj.get('description', obj['type'])}", 
                              (10, y_pos), color=color, fontsize=14)
                y_pos += 18
    
    def draw_inventory(self, screen):
        """Draw inventory."""
        if self.inventory:
            screen.draw.text("Inventory:", (WIDTH - 150, 10), 
                          color=(255, 255, 255), fontsize=16)
            y_pos = 30
            for item in self.inventory:
                item_colors = {
                    'key': (255, 215, 0),
                    'gem': (0, 191, 255),
                    'scroll': (255, 255, 255),
                    'coin': (255, 215, 0),
                }
                color = item_colors.get(item, (255, 255, 255))
                screen.draw.filled_circle((WIDTH - 140, y_pos), 8, color)
                screen.draw.text(item.title(), (WIDTH - 125, y_pos - 6), 
                              color=(255, 255, 255), fontsize=12)
                y_pos += 25
    
    def draw_level_start(self, screen):
        """Draw level start countdown overlay."""
        # Draw semi-transparent overlay (dark background)
        overlay_rect = Rect((0, 0), (WIDTH, HEIGHT))
        screen.draw.filled_rect(overlay_rect, (0, 0, 0))
        

        time_left = 3.0 - self.level_start_timer
        countdown = int(time_left) + 1
        if countdown > 3:
            countdown = 3
        

        screen.draw.text("Parabens! Voce passou de Nivel!", 
                        (WIDTH // 2 - 180, HEIGHT // 2 - 120),
                        color=(255, 255, 100), fontsize=40)
        

        screen.draw.text("Comecar proximo nivel em:", 
                        (WIDTH // 2 - 140, HEIGHT // 2 - 50),
                        color=(200, 200, 255), fontsize=32)
        

        if countdown > 0:
            countdown_text = str(countdown)
            screen.draw.text(countdown_text, 
                           (WIDTH // 2 - 40, HEIGHT // 2 - 10),
                           color=(100, 255, 100), fontsize=96)
        else:
            screen.draw.text("COMECE!", 
                           (WIDTH // 2 - 100, HEIGHT // 2 - 10),
                           color=(100, 255, 100), fontsize=56)
    
    def draw_game_over(self, screen):
        """Draw game over screen."""
        screen.fill((30, 30, 30))
        

        screen.draw.text("GAME OVER!", 
                        (WIDTH // 2 - 120, HEIGHT // 2 - 120),
                        color=(255, 100, 100), fontsize=56)
        

        screen.draw.text("Voce foi capturado!", 
                        (WIDTH // 2 - 110, HEIGHT // 2 - 60),
                        color=(255, 150, 150), fontsize=28)
        

        if not hasattr(self, 'game_over_restart_button') or self.game_over_restart_button is None:
            self.game_over_restart_button = Button(WIDTH // 2, HEIGHT // 2 + 20, 200, 50, 
                                                   "Restart Game", self.start_game)
        if not hasattr(self, 'game_over_button') or self.game_over_button is None:
            self.game_over_button = Button(WIDTH // 2, HEIGHT // 2 + 80, 200, 50, 
                                          "Voltar ao Menu", self.return_to_menu)
        

        self.game_over_restart_button.draw(screen)
        self.game_over_button.draw(screen)
    
    def return_to_menu(self):
        self.state = MENU
        self.hero = None
        self.enemies = []
        self.items = []
        self.interactive_objects = []
        self.inventory = []
        self.current_mission_index = 0
        self.current_level = 1
        self.chaser_enemy = None
        self.game_over_button = None
        self.game_over_restart_button = None
        try:
            sounds.stop()
        except:
            pass
    
    def draw_victory(self, screen):
        """Draw victory screen."""
        screen.fill((20, 50, 20))
        screen.draw.text("VICTORY!", 
                        (WIDTH // 2 - 120, HEIGHT // 2 - 100),
                        color=(100, 255, 100), fontsize=64)
        screen.draw.text("You completed all missions!", 
                        (WIDTH // 2 - 180, HEIGHT // 2 - 20),
                        color=(255, 255, 255), fontsize=32)
        screen.draw.text("Click to return to menu", 
                        (WIDTH // 2 - 120, HEIGHT // 2 + 40),
                        color=(200, 200, 200), fontsize=24)



WIDTH = 800
HEIGHT = 600


game = Game()


def update(dt):
    """PgZero update function."""
    game.update(dt)


def on_mouse_down(pos):
    """PgZero mouse down handler."""
    game.on_mouse_down(pos)

def on_mouse_move(pos):
    """PgZero mouse move handler."""
    game.on_mouse_move(pos)

# Draw function
def draw():
    """PgZero draw function."""
    game.draw(screen)

