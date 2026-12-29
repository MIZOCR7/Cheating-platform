import pygame 


class Player(pygame.sprite.Sprite):
  def __init__(self, x, y, ):
    self.x_pos = x
    self.y_pos = y 
    self.direction = 1
    self.state = 'idle' 
      
  def input(self):
    keys = pygame.key.get_pressed()
    if keys[pygame.K_d]:
      
      
  def move(self):
    pass 
  
  def update(self):
    self.input()
    self.move()
