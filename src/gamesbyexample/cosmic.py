import tkinter as tk
import random
import math
from typing import List, Tuple

class SpaceShooter:
    def __init__(self, root):
        self.root = root
        self.root.title("🚀 Cosmic Defender")
        self.root.resizable(False, False)
        self.root.configure(bg="#0a0a2a")
        
        # Game constants
        self.WIDTH = 800
        self.HEIGHT = 600
        self.PLAYER_SPEED = 8
        self.BULLET_SPEED = 12
        self.ENEMY_SPEED = 3
        self.POWERUP_DURATION = 300  # frames
        
        # Colors
        self.BG_COLOR = "#0a0a2a"
        self.PLAYER_COLOR = "#4FC3F7"
        self.ENEMY_COLOR = "#FF5252"
        self.BULLET_COLOR = "#FFEB3B"
        self.POWERUP_COLOR = "#69F0AE"
        self.TEXT_COLOR = "white"
        self.STAR_COLORS = ["#FFFFFF", "#FFEB3B", "#4FC3F7", "#FF5252"]
        
        # Game state
        self.score = 0
        self.high_score = 0
        self.lives = 3
        self.level = 1
        self.game_running = False
        self.powerup_active = False
        self.powerup_timer = 0
        self.powerup_type = None
        
        # Game objects
        self.player = None
        self.bullets: List[dict] = []
        self.enemies: List[dict] = []
        self.powerups: List[dict] = []
        self.particles: List[dict] = []
        self.stars: List[dict] = []
        
        # Initialize UI and game
        self.setup_ui()
        self.init_stars()
        self.reset_game()
        
    def setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        header_frame.pack(pady=10)
        
        self.title_label = tk.Label(
            header_frame, 
            text="🚀 Cosmic Defender", 
            font=("Arial", 24, "bold"), 
            fg=self.TEXT_COLOR, 
            bg=self.BG_COLOR
        )
        self.title_label.pack()
        
        # Stats display
        stats_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        stats_frame.pack(pady=5)
        
        self.stats_label = tk.Label(
            stats_frame,
            text="Score: 0 | High Score: 0 | Lives: 3 | Level: 1",
            font=("Arial", 12),
            fg=self.TEXT_COLOR,
            bg=self.BG_COLOR
        )
        self.stats_label.pack()
        
        # Game canvas
        self.canvas = tk.Canvas(
            self.root,
            width=self.WIDTH,
            height=self.HEIGHT,
            bg=self.BG_COLOR,
            highlightthickness=0
        )
        self.canvas.pack(pady=10)
        
        # Controls info
        controls_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        controls_frame.pack(pady=5)
        
        controls_text = "🎮 Controls: Arrow Keys to move | Space to shoot | P to pause | R to restart"
        self.controls_label = tk.Label(
            controls_frame,
            text=controls_text,
            font=("Arial", 10),
            fg="#AAAAAA",
            bg=self.BG_COLOR
        )
        self.controls_label.pack()
        
        # Message display
        self.message_label = tk.Label(
            self.root,
            text="Press SPACE to start!",
            font=("Arial", 14, "bold"),
            fg="#FFD700",
            bg=self.BG_COLOR
        )
        self.message_label.pack(pady=5)
        
        # Bind keys
        self.root.bind('<Left>', self.move_player)
        self.root.bind('<Right>', self.move_player)
        self.root.bind('<Up>', self.move_player)
        self.root.bind('<Down>', self.move_player)
        self.root.bind('<space>', self.shoot)
        self.root.bind('p', self.toggle_pause)
        self.root.bind('P', self.toggle_pause)
        self.root.bind('r', self.reset_game)
        self.root.bind('R', self.reset_game)
        
    def init_stars(self):
        """Initialize background stars"""
        self.stars = []
        for _ in range(100):
            star = {
                'x': random.randint(0, self.WIDTH),
                'y': random.randint(0, self.HEIGHT),
                'size': random.uniform(0.5, 2),
                'speed': random.uniform(0.5, 2),
                'color': random.choice(self.STAR_COLORS)
            }
            self.stars.append(star)
    
    def reset_game(self, event=None):
        """Reset the game to initial state"""
        self.player = {'x': self.WIDTH // 2, 'y': self.HEIGHT - 80, 'width': 50, 'height': 40}
        self.bullets = []
        self.enemies = []
        self.powerups = []
        self.particles = []
        self.score = 0
        self.lives = 3
        self.level = 1
        self.game_running = False
        self.powerup_active = False
        self.powerup_timer = 0
        self.message_label.config(text="Press SPACE to start!")
        self.update_stats()
        self.draw_game()
    
    def update_stats(self):
        """Update the stats display"""
        powerup_text = ""
        if self.powerup_active:
            powerup_text = f" | 🔥 {self.powerup_type.upper()}"
        
        self.stats_label.config(
            text=f"Score: {self.score} | High Score: {self.high_score} | Lives: {self.lives} | Level: {self.level}{powerup_text}"
        )
    
    def draw_game(self):
        """Draw the current game state"""
        self.canvas.delete("all")
        
        # Draw stars (parallax background)
        for star in self.stars:
            self.canvas.create_oval(
                star['x'], star['y'],
                star['x'] + star['size'], star['y'] + star['size'],
                fill=star['color'], outline=""
            )
        
        # Draw player (spaceship)
        if self.player:
            # Spaceship body
            points = [
                self.player['x'], self.player['y'] - 20,
                self.player['x'] - 25, self.player['y'] + 20,
                self.player['x'] + 25, self.player['y'] + 20
            ]
            self.canvas.create_polygon(points, fill=self.PLAYER_COLOR, outline="white", width=2)
            
            # Cockpit
            self.canvas.create_oval(
                self.player['x'] - 8, self.player['y'] - 10,
                self.player['x'] + 8, self.player['y'] + 5,
                fill="#1A237E", outline="white", width=1
            )
            
            # Engines
            engine_color = "#FF6D00" if random.random() > 0.7 else "#FF9800"
            self.canvas.create_polygon([
                self.player['x'] - 15, self.player['y'] + 20,
                self.player['x'] - 5, self.player['y'] + 35,
                self.player['x'] + 5, self.player['y'] + 35,
                self.player['x'] + 15, self.player['y'] + 20
            ], fill=engine_color, outline="")
        
        # Draw bullets
        for bullet in self.bullets:
            self.canvas.create_oval(
                bullet['x'] - 3, bullet['y'] - 8,
                bullet['x'] + 3, bullet['y'] + 8,
                fill=self.BULLET_COLOR, outline=""
            )
            
            # Bullet trail
            for i in range(3):
                self.canvas.create_oval(
                    bullet['x'] - 1, bullet['y'] + 8 + i * 4,
                    bullet['x'] + 1, bullet['y'] + 12 + i * 4,
                    fill="#FFA000", outline=""
                )
        
        # Draw enemies
        for enemy in self.enemies:
            # Enemy ship
            points = [
                enemy['x'], enemy['y'] + 20,
                enemy['x'] - 20, enemy['y'] - 10,
                enemy['x'] - 10, enemy['y'] - 20,
                enemy['x'] + 10, enemy['y'] - 20,
                enemy['x'] + 20, enemy['y'] - 10
            ]
            self.canvas.create_polygon(points, fill=self.ENEMY_COLOR, outline="#B71C1C", width=2)
            
            # Enemy details
            self.canvas.create_oval(
                enemy['x'] - 6, enemy['y'] - 5,
                enemy['x'] + 6, enemy['y'] + 5,
                fill="#1A237E", outline=""
            )
        
        # Draw powerups
        for powerup in self.powerups:
            color = self.POWERUP_COLOR
            if powerup['type'] == 'rapid':
                color = "#FF4081"
            elif powerup['type'] == 'shield':
                color = "#40C4FF"
            
            self.canvas.create_rectangle(
                powerup['x'] - 15, powerup['y'] - 15,
                powerup['x'] + 15, powerup['y'] + 15,
                fill=color, outline="white", width=2
            )
            
            # Powerup icon
            if powerup['type'] == 'rapid':
                self.canvas.create_text(powerup['x'], powerup['y'], text="⚡", font=("Arial", 12))
            elif powerup['type'] == 'shield':
                self.canvas.create_text(powerup['x'], powerup['y'], text="🛡️", font=("Arial", 12))
            else:
                self.canvas.create_text(powerup['x'], powerup['y'], text="💎", font=("Arial", 12))
        
        # Draw particles
        for particle in self.particles:
            self.canvas.create_oval(
                particle['x'] - particle['size'], particle['y'] - particle['size'],
                particle['x'] + particle['size'], particle['y'] + particle['size'],
                fill=particle['color'], outline=""
            )
        
        # Draw player shield if active
        if self.powerup_active and self.powerup_type == 'shield':
            self.canvas.create_oval(
                self.player['x'] - 35, self.player['y'] - 35,
                self.player['x'] + 35, self.player['y'] + 45,
                outline="#40C4FF", width=3, dash=(5, 2)
            )
    
    def move_player(self, event):
        """Move the player based on key press"""
        if not self.game_running:
            return
            
        if event.keysym == 'Left' and self.player['x'] > 40:
            self.player['x'] -= self.PLAYER_SPEED
        elif event.keysym == 'Right' and self.player['x'] < self.WIDTH - 40:
            self.player['x'] += self.PLAYER_SPEED
        elif event.keysym == 'Up' and self.player['y'] > 50:
            self.player['y'] -= self.PLAYER_SPEED
        elif event.keysym == 'Down' and self.player['y'] < self.HEIGHT - 50:
            self.player['y'] += self.PLAYER_SPEED
    
    def shoot(self, event=None):
        """Player shoots a bullet"""
        if not self.game_running:
            self.start_game()
            return
            
        bullet_speed = self.BULLET_SPEED
        if self.powerup_active and self.powerup_type == 'rapid':
            bullet_speed *= 1.5
            
        self.bullets.append({
            'x': self.player['x'],
            'y': self.player['y'] - 20,
            'speed': bullet_speed
        })
        
        # Add muzzle flash particles
        for _ in range(5):
            self.particles.append({
                'x': self.player['x'] + random.randint(-10, 10),
                'y': self.player['y'] - 15,
                'vx': random.uniform(-2, 2),
                'vy': random.uniform(-1, 1),
                'size': random.uniform(1, 3),
                'color': random.choice(["#FFEB3B", "#FF9800", "#FF6D00"]),
                'life': 20
            })
    
    def start_game(self):
        """Start the game"""
        self.game_running = True
        self.message_label.config(text="")
        self.game_loop()
    
    def toggle_pause(self, event=None):
        """Toggle game pause state"""
        if self.game_running:
            self.game_running = False
            self.message_label.config(text="⏸️ Game Paused - Press P to continue")
        else:
            self.game_running = True
            self.message_label.config(text="")
            self.game_loop()
    
    def spawn_enemy(self):
        """Spawn a new enemy"""
        enemy_types = ['basic', 'fast', 'tank']
        weights = [0.7, 0.2, 0.1]  # Probability weights
        
        enemy_type = random.choices(enemy_types, weights=weights)[0]
        
        if enemy_type == 'basic':
            speed = self.ENEMY_SPEED + self.level * 0.2
            health = 1
        elif enemy_type == 'fast':
            speed = self.ENEMY_SPEED * 1.5 + self.level * 0.3
            health = 1
        else:  # tank
            speed = self.ENEMY_SPEED * 0.7 + self.level * 0.1
            health = 3
        
        self.enemies.append({
            'x': random.randint(50, self.WIDTH - 50),
            'y': random.randint(-100, -40),
            'speed': speed,
            'health': health,
            'type': enemy_type
        })
    
    def spawn_powerup(self):
        """Spawn a powerup with chance"""
        if random.random() < 0.02:  # 2% chance per frame
            powerup_types = ['rapid', 'shield', 'score']
            powerup_type = random.choice(powerup_types)
            
            self.powerups.append({
                'x': random.randint(30, self.WIDTH - 30),
                'y': -20,
                'speed': 2,
                'type': powerup_type
            })
    
    def create_explosion(self, x, y, color="#FF5252"):
        """Create explosion particles"""
        for _ in range(15):
            self.particles.append({
                'x': x,
                'y': y,
                'vx': random.uniform(-3, 3),
                'vy': random.uniform(-3, 3),
                'size': random.uniform(2, 5),
                'color': color,
                'life': 30
            })
    
    def update_particles(self):
        """Update and remove old particles"""
        new_particles = []
        for particle in self.particles:
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            particle['life'] -= 1
            
            if particle['life'] > 0:
                new_particles.append(particle)
        self.particles = new_particles
    
    def update_stars(self):
        """Update star positions for parallax effect"""
        for star in self.stars:
            star['y'] += star['speed']
            if star['y'] > self.HEIGHT:
                star['y'] = 0
                star['x'] = random.randint(0, self.WIDTH)
    
    def game_loop(self):
        """Main game loop"""
        if not self.game_running:
            return
        
        # Update stars
        self.update_stars()
        
        # Spawn enemies based on level
        spawn_chance = 0.03 + (self.level * 0.01)
        if random.random() < spawn_chance:
            self.spawn_enemy()
        
        # Spawn powerups
        self.spawn_powerup()
        
        # Update bullets
        new_bullets = []
        for bullet in self.bullets:
            bullet['y'] -= bullet['speed']
            if bullet['y'] > 0:
                new_bullets.append(bullet)
        self.bullets = new_bullets
        
        # Update enemies and check collisions
        new_enemies = []
        for enemy in self.enemies:
            enemy['y'] += enemy['speed']
            
            # Check if enemy hit player
            if (abs(enemy['x'] - self.player['x']) < 30 and 
                abs(enemy['y'] - self.player['y']) < 30):
                if not self.powerup_active or self.powerup_type != 'shield':
                    self.lives -= 1
                    self.create_explosion(self.player['x'], self.player['y'], "#4FC3F7")
                    if self.lives <= 0:
                        self.game_over()
                        return
                self.create_explosion(enemy['x'], enemy['y'])
                continue
            
            # Check bullet collisions
            hit = False
            for bullet in self.bullets:
                if (abs(bullet['x'] - enemy['x']) < 20 and 
                    abs(bullet['y'] - enemy['y']) < 20):
                    enemy['health'] -= 1
                    self.create_explosion(bullet['x'], bullet['y'], "#FFEB3B")
                    if enemy['health'] <= 0:
                        self.score += 10 * self.level
                        self.create_explosion(enemy['x'], enemy['y'])
                        hit = True
                    break
            
            if not hit and enemy['y'] < self.HEIGHT + 50:
                new_enemies.append(enemy)
        
        self.enemies = new_enemies
        
        # Update powerups
        new_powerups = []
        for powerup in self.powerups:
            powerup['y'] += powerup['speed']
            
            # Check if player collected powerup
            if (abs(powerup['x'] - self.player['x']) < 30 and 
                abs(powerup['y'] - self.player['y']) < 30):
                self.activate_powerup(powerup['type'])
                self.create_explosion(powerup['x'], powerup['y'], self.POWERUP_COLOR)
            elif powerup['y'] < self.HEIGHT + 20:
                new_powerups.append(powerup)
        
        self.powerups = new_powerups
        
        # Update powerup timer
        if self.powerup_active:
            self.powerup_timer -= 1
            if self.powerup_timer <= 0:
                self.powerup_active = False
                self.powerup_type = None
        
        # Update particles
        self.update_particles()
        
        # Level up
        if self.score >= self.level * 100:
            self.level += 1
            self.message_label.config(text=f"🚀 Level {self.level}! Enemies are faster!", fg="#FFD700")
            self.root.after(2000, lambda: self.message_label.config(text=""))
        
        # Update high score
        if self.score > self.high_score:
            self.high_score = self.score
        
        self.update_stats()
        self.draw_game()
        
        # Continue game loop
        if self.game_running:
            self.root.after(16, self.game_loop)  # ~60 FPS
    
    def activate_powerup(self, powerup_type):
        """Activate a powerup"""
        self.powerup_active = True
        self.powerup_type = powerup_type
        self.powerup_timer = self.POWERUP_DURATION
        
        if powerup_type == 'rapid':
            self.message_label.config(text="⚡ Rapid Fire Activated!", fg="#FF4081")
        elif powerup_type == 'shield':
            self.message_label.config(text="🛡️ Shield Activated!", fg="#40C4FF")
        else:  # score
            self.score += 50
            self.message_label.config(text="💎 +50 Points!", fg="#69F0AE")
        
        self.root.after(1500, lambda: self.message_label.config(text=""))
    
    def game_over(self):
        """Handle game over"""
        self.game_running = False
        self.message_label.config(text="💥 Game Over! Press R to restart", fg="#FF5252")
        self.create_explosion(self.player['x'], self.player['y'], "#4FC3F7")

if __name__ == "__main__":
    root = tk.Tk()
    game = SpaceShooter(root)
    root.mainloop()