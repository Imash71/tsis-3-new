import pygame
class Coin(pygame.sprite.Sprite):
   def __init__(self,img,x,y):
       super().__init__()
       self.image = img
       self.rect = self.image.get_rect(center=(x,y))
   def update(self):
       self.rect.y += 5
       if self.rect.y > 900:
           self.kill()