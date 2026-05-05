import pygame
class MyCar(pygame.sprite.Sprite):
   def __init__(self,pos,img):
       super().__init__()
       self.image = img
       self.rect = self.image.get_rect(center=pos)
   def move(self,speed):
       keys = pygame.key.get_pressed()
       if keys[pygame.K_LEFT]: self.rect.x -= speed
       if keys[pygame.K_RIGHT]: self.rect.x += speed
   def draw(self,screen):
       screen.blit(self.image,self.rect)
   def crash(self,sound,group):
       for c in group:
           if self.rect.colliderect(c.rect):
               if sound: sound.play()
               return True
       return False