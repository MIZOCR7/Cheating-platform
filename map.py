import pygame, sys, json
import os
pygame.init()


WIDTH = 1280
HEIGHT = 720
TILE_SIZE = 40 
COLS = WIDTH // TILE_SIZE
ROWS = HEIGHT // TILE_SIZE 

BLACK = (0, 0, 0)
GRAY = (30, 30, 30) 
WHITE = (255, 255, 255)   
FAKE_COLOR = (200, 200, 200)

SPIKE_COLOR = (255, 60, 60) 
GOAL_COLOR = (50, 220, 100) 

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Editor") 


class Builder():
  def __init__(self, cols, rows, tile_size):
    self.cols = cols
    self.rows = rows  
    self.tile_size = tile_size 
    self.grid = self.building_grid() 
    self.selected_tile = 1 
  
  def building_grid(self, filename='level.json'):
    if os.path.exists(filename):
      with open(filename, 'r') as file:
        return json.load(file)['map']
    return [[0 for _ in range(self.cols)] for _ in range(self.rows)] 
  
  def handle_mouse(self):
    mouse_buttons = pygame.mouse.get_pressed() 
    if mouse_buttons[0] or mouse_buttons[2]:
      mx, my = pygame.mouse.get_pos()
      col = mx // self.tile_size
      row = my // self.tile_size 
      
      if 0 <= row < self.rows and 0 <= col < self.cols:
        if mouse_buttons[0]:
          self.grid[row][col] = self.selected_tile
        elif mouse_buttons[2]:
          self.grid[row][col] = 0
  
  def drawer(self, surface):
    surface.fill(BLACK) 
    
    for row in range(self.rows):
      for col in range(self.cols):
        tile = self.grid[row][col]
        rect = (col * self.tile_size, row * self.tile_size, self.tile_size, self.tile_size) 
        
        if tile == 1:
          pygame.draw.rect(surface, WHITE, rect)
        elif tile==2:
          pygame.draw.rect(surface, FAKE_COLOR, rect) 
        elif tile == 3:
          pygame.draw.rect(surface, SPIKE_COLOR, rect)
        elif tile == 4:
          pygame.draw.rect(surface, GOAL_COLOR, rect) 
          
        pygame.draw.rect(surface, GRAY, rect, 1) 
        
  def save_map(self, filename='level.json'):
    data = {
      'tile_size': self.tile_size,
      'legend': {
        '0': 'empty_black',
        '1': 'solid_ground',
        '2': 'fake_cheat_ground',
        '3': 'spike',
        '4': 'goal_door'
      },
      'map': self.grid
    }
    with open(filename, 'w') as file:
      json.dump(data, file, indent=4)
    print(f"saved file to {filename} :)")
    

editor = Builder(COLS, ROWS, TILE_SIZE) 

while True:
  for event in pygame.event.get(): 
    if event.type == pygame.QUIT:
      pygame.quit()
      sys.exit()
    
    if event.type == pygame.KEYDOWN:
      if event.key == pygame.K_1:
        editor.selected_tile = 1
        print('main one')
      elif event.key == pygame.K_2:
        editor.selected_tile = 2
        print("Cheating_right")
      elif event.key == pygame.K_3:
        editor.selected_tile = 3
        print('spikes')
      elif event.key == pygame.K_4:
        editor.selected_tile = 4
        print('goal') 
      elif event.key == pygame.K_s:
        editor.save_map()  
    
  editor.handle_mouse()
  editor.drawer(screen)
  pygame.display.update() 

