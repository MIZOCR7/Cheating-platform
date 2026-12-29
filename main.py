import pygame, sys, json 
from player import Player 


pygame.init() 


WIDTH = 1280
HEIGHT = 720 

screen = pygame.display.set_mode((WIDTH, HEIGHT)) 
pygame.display.set_caption("Cheating Game") 

clock = pygame.time.Clock() 

BG_COLOR = (242, 223, 6) 
tile_color = (211, 78, 43)
spike_color = (211, 78, 43)
goal_color = (255, 255, 255)

font = pygame.font.SysFont(None, 48) 

def load_map(filename='level.json'):
  with open(filename, 'r') as file:
    return json.load(file) 
  
map_data = load_map() 
tile_size = map_data['tile_size'] 
grid = map_data['map'] 



solid_tiles = []
fake_tiles = []
spike_tiles = []
goal_tiles = []

for row_index, row in enumerate(grid):
  for col_index, tile_id in enumerate(row):
    x = col_index * tile_size
    y = row_index * tile_size 
    if tile_id == 1:
      solid_tiles.append(pygame.Rect(x, y, tile_size, tile_size)) 
    elif tile_id == 2:
      fake_tiles.append(pygame.Rect(x, y, tile_size, tile_size)) 
    elif tile_id == 3:
      spike_tiles.append(pygame.Rect(x+6, y+16, tile_size-12, tile_size-16)) 
    elif tile_id == 4:
      goal_tiles.append(pygame.Rect(x,y,tile_size,tile_size)) 


player = Player(50,50) 
 

def main():
  active_fake_tiles = fake_tiles.copy() 
  triggered_fakes = []
  deaths = 0
  game_won = False 
  death_timer = 0
  
  while True:
    clock.tick(60) 
    for event in pygame.event.get():
      if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
        pygame.quit()
        sys.exit() 
      elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
        game_won = False
        deaths = 0
        death_timer = 0
        player.respawn()
        active_fake_tiles = fake_tiles.copy()
        triggered_fakes.clear() 
    
    screen.fill(BG_COLOR) 
    
    for tile in solid_tiles:
      pygame.draw.rect(screen, tile_color, tile)
    for tile in active_fake_tiles[:]: 
      if player.rect.colliderect(tile):
        active_fake_tiles.remove(tile) 
        triggered_fakes.append(tile)
      else:
        pygame.draw.rect(screen, tile_color, tile) 
    for tile in triggered_fakes:
      pygame.draw.rect(screen, (255, 255, 255), tile, 2)
    
    for spike in spike_tiles:
      pygame.draw.rect(screen, spike_color, spike)
    
    for goal in goal_tiles:
      pygame.draw.rect(screen, goal_color, goal)
    
    if not game_won:
      if death_timer == 0:
        player.update(screen, solid_tiles) 
        
        died = player.rect.top > HEIGHT
        for spike in spike_tiles:
          if player.rect.colliderect(spike):
            died = True 
        
        if died:
          deaths += 1
          death_timer = 20
        else:
          for goal in goal_tiles:
            if player.rect.colliderect(goal):
              game_won = True
      
      if death_timer > 0:
        pygame.draw.rect(screen, (255, 255, 0), player.rect)
        death_timer -= 1
        if death_timer == 0:
          player.respawn()
          active_fake_tiles = fake_tiles.copy()
          triggered_fakes.clear()
    else:
      player.draw(screen)
      win_text = font.render(f"You Beat it Deaths: {deaths} (press R to replay)", True, (0, 0, 0))
      screen.blit(win_text, (WIDTH // 2 - win_text.get_width() // 2, HEIGHT // 2 - 24))
      
    death_text = font.render(f"Deaths: {deaths}", True, (0,0,0))
    screen.blit(death_text, (20,20)) 
          
       
    pygame.display.update() 
  

if __name__ == '__main__':
  main()
