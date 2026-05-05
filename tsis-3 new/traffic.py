import pygame
class TrafficCar(pygame.sprite.Sprite):
   def __init__(self,img,pos,speed,player):
       super().__init__()
       self.image = img
       self.rect = self.image.get_rect(center=pos)
       self.speed = speed
   def update(self):
       self.rect.y += self.speed
       if self.rect.y > 900:
           self.kill()