import tkinter as tk
from tkinter import messagebox
import random

WIDTH = 12
HEIGHT = 10
FOW_RADIUS = 3

# Emoji tiles
TILE_FLOOR = '·'
TILE_WALL = '🧱'
TILE_PLAYER = '🧙'
TILE_ENEMY = '👹'
TILE_TREASURE = '💰'
TILE_TRAP = '🕳️'
TILE_HEALTH = '❤️'

DIRECTIONS = {'Up': (-1, 0), 'Down': (1, 0), 'Left': (0, -1), 'Right': (0, 1)}

class GameApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🏰 Roguelike Dungeon Crawler 🏰")
        self.resizable(False, False)
        self.geometry("600x700")
        self.configure(bg="#2C2C2C")
        
        # Style configuration
        self.style = {
            "bg": "#2C2C2C",
            "fg": "white",
            "font_title": ("Arial", 18, "bold"),
            "font_status": ("Arial", 12),
            "font_map": ("Segoe UI Emoji", 20),
            "highlight": "#FFD700",
            "danger": "#FF6B6B",
            "success": "#4ECDC4"
        }
        
        self.game = self.new_game()

        # Header
        header_frame = tk.Frame(self, bg=self.style["bg"])
        header_frame.pack(pady=10)
        
        self.title_label = tk.Label(header_frame, text="🏰 Roguelike Dungeon Crawler 🏰", 
                                   font=self.style["font_title"], 
                                   bg=self.style["bg"], fg=self.style["highlight"])
        self.title_label.pack()

        # Map display
        map_frame = tk.Frame(self, bg=self.style["bg"])
        map_frame.pack(pady=10)
        
        self.map_text = tk.Text(map_frame, width=WIDTH+2, height=HEIGHT, 
                               font=self.style["font_map"], 
                               bg="black", fg="white", 
                               borderwidth=2, relief="solid",
                               spacing2=2)
        self.map_text.pack()

        # Status display
        status_frame = tk.Frame(self, bg=self.style["bg"])
        status_frame.pack(pady=10, fill="x")
        
        # Health bar
        health_frame = tk.Frame(status_frame, bg=self.style["bg"])
        health_frame.pack(fill="x", padx=20)
        
        self.health_label = tk.Label(health_frame, text="❤️ Health:", 
                                    font=self.style["font_status"], 
                                    bg=self.style["bg"], fg="white")
        self.health_label.pack(side="left")
        
        self.health_bar = tk.Label(health_frame, text="", 
                                  font=self.style["font_status"], 
                                  bg=self.style["bg"], fg=self.style["danger"])
        self.health_bar.pack(side="left", padx=(5, 0))
        
        # Inventory
        inventory_frame = tk.Frame(status_frame, bg=self.style["bg"])
        inventory_frame.pack(fill="x", padx=20, pady=5)
        
        self.inventory_label = tk.Label(inventory_frame, text="🎒 Inventory:", 
                                       font=self.style["font_status"], 
                                       bg=self.style["bg"], fg="white")
        self.inventory_label.pack(side="left")
        
        self.inventory_display = tk.Label(inventory_frame, text="", 
                                         font=self.style["font_status"], 
                                         bg=self.style["bg"], fg=self.style["success"])
        self.inventory_display.pack(side="left", padx=(5, 0))

        # Message display
        message_frame = tk.Frame(self, bg=self.style["bg"], height=60)
        message_frame.pack(pady=10, fill="x", padx=20)
        message_frame.pack_propagate(False)
        
        self.message_label = tk.Label(message_frame, text="", 
                                     font=self.style["font_status"], 
                                     bg="#1A1A1A", fg="white",
                                     wraplength=500, justify="center",
                                     borderwidth=2, relief="solid", padx=10, pady=10)
        self.message_label.pack(fill="both", expand=True)

        # Controls help
        controls_frame = tk.Frame(self, bg=self.style["bg"])
        controls_frame.pack(pady=10)
        
        controls_text = "🎮 Controls: Arrow Keys/WASD to move | I for Inventory"
        self.controls_label = tk.Label(controls_frame, text=controls_text,
                                      font=("Arial", 10), 
                                      bg=self.style["bg"], fg="#AAAAAA")
        self.controls_label.pack()

        # Bind keys
        self.bind('<Up>', self.key_handler)
        self.bind('<Down>', self.key_handler)
        self.bind('<Left>', self.key_handler)
        self.bind('<Right>', self.key_handler)
        self.bind('w', self.key_handler)
        self.bind('a', self.key_handler)
        self.bind('s', self.key_handler)
        self.bind('d', self.key_handler)
        self.bind('i', self.key_handler)
        self.bind('r', self.key_handler)  # Restart game

        self.update_ui()

    def new_game(self):
        dungeon, rooms = self.make_dungeon()
        px, py = random.choice(rooms)
        enemies = []
        free_cells = [(i, j) for i in range(HEIGHT) for j in range(WIDTH) 
                     if dungeon[i][j] == TILE_FLOOR and (i, j) != (px, py)]
        
        # Add enemies, treasures, traps, and health potions
        for _ in range(4):
            ex, ey = random.choice(free_cells)
            free_cells.remove((ex, ey))
            enemies.append({'pos': [ex, ey], 'hp': 5, 'alive': True})
            
        return {
            'dungeon': dungeon,
            'player': {'pos': [px, py], 'hp': 15, 'max_hp': 15, 'inventory': []},
            'enemies': enemies,
            'msg': 'Welcome! Explore the dungeon and collect treasure!',
            'game_over': False
        }

    def make_dungeon(self):
        dungeon = [[TILE_WALL]*WIDTH for _ in range(HEIGHT)]
        rooms = []
        
        # Generate rooms
        for _ in range(random.randint(4, 6)):
            w, h = random.randint(3, 5), random.randint(2, 4)
            x, y = random.randint(1, HEIGHT-h-1), random.randint(1, WIDTH-w-1)
            for i in range(x, x+h):
                for j in range(y, y+w):
                    dungeon[i][j] = TILE_FLOOR
            rooms.append((x+h//2, y+w//2))
        
        # Connect rooms with corridors
        for i in range(len(rooms)-1):
            x1, y1 = rooms[i]
            x2, y2 = rooms[i+1]
            for i in range(min(x1, x2), max(x1, x2)+1):
                dungeon[i][y1] = TILE_FLOOR
            for j in range(min(y1, y2), max(y1, y2)+1):
                dungeon[x2][j] = TILE_FLOOR
        
        # Place items
        free_cells = [(i, j) for i in range(HEIGHT) for j in range(WIDTH) 
                     if dungeon[i][j] == TILE_FLOOR]
        
        # Treasures
        treasures = random.sample(free_cells, k=3)
        for tx, ty in treasures:
            dungeon[tx][ty] = 'T'
            free_cells.remove((tx, ty))
        
        # Traps
        traps = random.sample(free_cells, k=3)
        for tx, ty in traps:
            dungeon[tx][ty] = 'X'
            free_cells.remove((tx, ty))
            
        # Health potions
        healths = random.sample(free_cells, k=2)
        for hx, hy in healths:
            dungeon[hx][hy] = 'H'
            free_cells.remove((hx, hy))
            
        return dungeon, rooms

    def update_ui(self):
        self.map_text.delete('1.0', tk.END)
        px, py = self.game['player']['pos']
        
        # Create map with fog of war
        for x in range(HEIGHT):
            row = ''
            for y in range(WIDTH):
                # Fog of war - only show tiles within radius
                if abs(x - px) + abs(y - py) > FOW_RADIUS:
                    row += '  '  # Empty space for fog
                    continue
                    
                tile = self.game['dungeon'][x][y]
                
                # Player
                if (x, y) == (px, py):
                    row += TILE_PLAYER + ' '
                # Enemies
                elif (x, y) in [tuple(e['pos']) for e in self.game['enemies'] if e['alive']]:
                    row += TILE_ENEMY + ' '
                # Special tiles
                elif tile == 'T':
                    row += TILE_TREASURE + ' '
                elif tile == 'X':
                    row += TILE_TRAP + ' '
                elif tile == 'H':
                    row += TILE_HEALTH + ' '
                else:
                    row += tile + ' '
                    
            self.map_text.insert(tk.END, row + '\n')
        
        # Update health bar with visual representation
        hp = self.game['player']['hp']
        max_hp = self.game['player']['max_hp']
        health_bar = '❤️' * hp + '♡' * (max_hp - hp)
        self.health_bar.config(text=f"{hp}/{max_hp} {health_bar}")
        
        # Update inventory
        inv = self.game['player']['inventory']
        treasure_count = inv.count('treasure')
        health_count = inv.count('health_potion')
        inventory_text = f"💰×{treasure_count} ❤️×{health_count}"
        self.inventory_display.config(text=inventory_text)
        
        # Update message
        self.message_label.config(text=self.game['msg'])
        
        # Game over check
        if self.game['player']['hp'] <= 0 and not self.game['game_over']:
            self.game['game_over'] = True
            self.game['msg'] = "💀 You died! Game over. Press R to restart."
            self.update_ui()
            messagebox.showinfo("Game Over", "You have been defeated! Press R to restart.")

    def key_handler(self, event):
        if self.game['game_over'] and event.keysym.lower() == 'r':
            self.game = self.new_game()
            self.update_ui()
            return
            
        if self.game['game_over']:
            return
            
        key = event.keysym.lower()
        if key in ['w', 'a', 's', 'd', 'up', 'down', 'left', 'right']:
            self.player_move(key)
        elif key == 'i':
            self.show_inventory()
        else:
            self.game['msg'] = "Use arrow keys/WASD to move, I for inventory"
            self.update_ui()

    def player_move(self, key):
        mapping = {
            'w': (-1, 0), 'up': (-1, 0),
            's': (1, 0), 'down': (1, 0),
            'a': (0, -1), 'left': (0, -1),
            'd': (0, 1), 'right': (0, 1)
        }
        dx, dy = mapping[key]
        px, py = self.game['player']['pos']
        nx, ny = px+dx, py+dy
        
        if 0 <= nx < HEIGHT and 0 <= ny < WIDTH and self.game['dungeon'][nx][ny] != TILE_WALL:
            # Check for enemy at destination
            enemy_found = None
            for e in self.game['enemies']:
                if e['alive'] and e['pos'] == [nx, ny]:
                    enemy_found = e
                    break
                    
            if enemy_found:
                enemy_found['hp'] -= 4
                self.game['msg'] = "⚔️ You hit the enemy for 4 damage!"
                if enemy_found['hp'] <= 0:
                    enemy_found['alive'] = False
                    self.game['msg'] = "🎯 You defeated the enemy!"
            else:
                # Move player
                self.game['player']['pos'] = [nx, ny]
                tile = self.game['dungeon'][nx][ny]
                
                if tile == 'T':
                    self.game['player']['inventory'].append('treasure')
                    self.game['dungeon'][nx][ny] = TILE_FLOOR
                    self.game['msg'] = "💰 You found treasure!"
                elif tile == 'X':
                    self.game['player']['hp'] -= 3
                    self.game['dungeon'][nx][ny] = TILE_FLOOR
                    self.game['msg'] = "💥 You stepped on a trap! Lost 3 HP!"
                elif tile == 'H':
                    self.game['player']['hp'] = min(self.game['player']['max_hp'], self.game['player']['hp'] + 5)
                    self.game['player']['inventory'].append('health_potion')
                    self.game['dungeon'][nx][ny] = TILE_FLOOR
                    self.game['msg'] = "❤️ You found a health potion! Restored 5 HP!"
                else:
                    self.game['msg'] = "Exploring..."
        else:
            self.game['msg'] = "🚧 A wall blocks your path."

        self.enemy_turn()
        self.update_ui()

    def enemy_turn(self):
        if self.game['player']['hp'] <= 0:
            return
            
        px, py = self.game['player']['pos']
        for e in self.game['enemies']:
            if not e['alive']:
                continue
            ex, ey = e['pos']
            dx = max(-1, min(1, px - ex))
            dy = max(-1, min(1, py - ey))
            newpos = [ex+dx, ey+dy]
            
            # Check if move is valid
            if (0 <= newpos[0] < HEIGHT and 0 <= newpos[1] < WIDTH and 
                self.game['dungeon'][newpos[0]][newpos[1]] != TILE_WALL and
                newpos != [px, py] and 
                not any(ev['alive'] and ev['pos'] == newpos for ev in self.game['enemies'])):
                e['pos'] = newpos
                
            # Attack player if adjacent
            if abs(px - e['pos'][0]) + abs(py - e['pos'][1]) == 1:
                self.game['player']['hp'] -= 2
                if self.game['player']['hp'] > 0:
                    self.game['msg'] = "👹 An enemy hit you for 2 damage!"

    def show_inventory(self):
        inv = self.game['player']['inventory']
        treasure_count = inv.count('treasure')
        health_count = inv.count('health_potion')
        
        if treasure_count == 0 and health_count == 0:
            self.game['msg'] = "🎒 Your inventory is empty."
        else:
            self.game['msg'] = f"🎒 Inventory: {treasure_count} treasure(s), {health_count} health potion(s)"
        self.update_ui()

if __name__ == '__main__':
    GameApp().mainloop()