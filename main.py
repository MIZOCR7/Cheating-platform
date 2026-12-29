import pygame, sys, json 
from player import Player 


pygame.init()

WIDTH = 1280
HEIGHT = 720 

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cheating Game") 


def load_map(filename='level.json'):
  with open(filename, 'r') as file:
    return json.load(file) 
  
map_data = load_map() 
tile_size = map_data['tile_size'] 
grid = map_data['map'] 

player = Player()


def main():
  while True:
    for event in pygame.event.get():
      if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
        pygame.quit()
        sys.exit() 
    
    screen.fill((0,0,255)) 
    
    for row_index, row in enumerate(grid):
      for col_index, tile_id in enumerate(row):
        x = col_index * tile_size
        y = row_index * tile_size 
        
        if tile_id == 1:
          color = (255, 255 ,255)
        elif tile_id == 2:
          color = (255,0,255)
        else:
          color = (34, 139, 34)  
        
        pygame.draw.rect(screen, color, (x, y, tile_size, tile_size)) 
    
  
    pygame.display.update() 
  

if __name__ == '__main__':
  main()
