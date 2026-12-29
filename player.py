import pygame 

pygame.mixer.init()

jump = pygame.mixer.Sound('jump.mp3')

class Player(pygame.sprite.Sprite):
  def __init__(self, x, y, ):
    super().__init__()
    self.start_pos = (x,y)
    self.rect = pygame.Rect(x, y, 30,30) 
    self.direction = 1 
    self.dx = 0
    self.y_vel = 0  
    self.gravity = 1
    self.speed = 6
    self.jump_power = -16
    self.on_ground = False 
      
  def input(self): 
    keys = pygame.key.get_pressed()
    self.dx = 0
    
    if keys[pygame.K_d]:
      self.direction = 1
      self.dx += self.speed 
    elif keys[pygame.K_a]:
      self.direction = -1
      self.dx -= self.speed 
    
    if keys[pygame.K_SPACE] and self.on_ground:
      self.y_vel = self.jump_power
      jump.play()
      self.on_ground = False  
      
  
  def respawn(self):
    self.rect.topleft = self.start_pos
    self.y_vel = 0
    self.dx = 0 
  
  
  def move(self, solid_tiles):
    self.rect.x += self.dx 
    
    for tile in solid_tiles:
      if self.rect.colliderect(tile):
        if self.dx > 0:
          self.rect.right = tile.left 
        elif self.dx < 0:
          self.rect.left = tile.right 
    
    self.y_vel += self.gravity
    if self.y_vel > 15:
      self.y_vel = 15
    
    self.rect.y += self.y_vel
    self.on_ground = False 
    
    for tile in solid_tiles:
      if self.rect.colliderect(tile):
        if self.y_vel > 0:
          self.rect.bottom = tile.top
          self.y_vel = 0
          self.on_ground = True 
        elif self.y_vel < 0:
          self.rect.top = tile.bottom
          self.y_vel = 0 
  
  
  def draw(self, screen):
    pygame.draw.rect(screen, (0, 0, 0), self.rect)
  
  def update(self, screen, solid_tiles): 
    self.input()
    self.move(solid_tiles) 
    self.draw(screen) 
