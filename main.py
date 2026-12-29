import pygame, sys, json 
from player import Player 


pygame.init()

WIDTH = 1280
HEIGHT = 720 

screen = pygame.display.set_mode((WIDTH, HEIGHT)) 
pygame.display.set_caption("Cheating Game") 

clock = pygame.time.Clock() 


def load_map(filename='level.json'):
  with open(filename, 'r') as file:
    return json.load(file) 
  
map_data = load_map() 
tile_size = map_data['tile_size'] 
grid = map_data['map'] 


solid_tiles = []
fake_tiles = []

for row_index, row in enumerate(grid):
  for col_index, tile_id in enumerate(row):
    x = col_index * tile_size
    y = row_index * tile_size 
    if tile_id == 1:
      solid_tiles.append(pygame.Rect(x, y, tile_size, tile_size))
    if tile_id == 2:
      fake_tiles.append(pygame.Rect(x, y, tile_size, tile_size)) 


player = Player(50,50) 
 

def main():
  
  while True:
    clock.tick(60) 
    for event in pygame.event.get():
      if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
        pygame.quit()
        sys.exit() 
    
    screen.fill((0,0,255)) 
    
    for tile in solid_tiles:
      pygame.draw.rect(screen, (255, 255, 255), tile)
    for tile in fake_tiles:
      pygame.draw.rect(screen, (255, 0, 255), tile) 
       
    player.update(screen, solid_tiles) 
      
    
  
    pygame.display.update() 
  

if __name__ == '__main__':
  main()
