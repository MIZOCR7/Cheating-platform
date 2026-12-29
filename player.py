import pygame 


class Player(pygame.sprite.Sprite):
  def __init__(self, x, y, ):
    super().__init__()
    self.rect = pygame.Rect(x, y, 30,30) 
    self.direction = 1 
    self.y_vel = 0 
    self.gravity = 0.75
    self.speed = 7
      
  def input(self):
    keys = pygame.key.get_pressed()
    if keys[pygame.K_d]:
      self.direction = 1
      self.rect.x += self.speed
    elif keys[pygame.K_a]:
      self.direction = -1
      self.rect.x -= self.speed 
    
    if keys[pygame.K_SPACE]:
      self.rect.y -= self.y_vel  
      
    if self.rect.y >= 300:
      self.rect.y = 300
      self.y_vel = 0 
    
  def move(self):
    self.y_vel += self.gravity 
    self.rect.y += self.y_vel 
  
  
  def draw(self, screen):
    pygame.draw.rect(screen, (255, 255, 255), self.rect)
  
  def update(self, screen, solid_tiles):
    self.input()
    self.move() 
    self.draw(screen) 
