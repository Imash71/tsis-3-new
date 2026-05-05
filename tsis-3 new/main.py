import pygame
import random
import os
from my_car import MyCar
from road import Road
from traffic import TrafficCar
from coin import Coin
pygame.init()
WIDTH, HEIGHT = 500, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
# ---------------- LANGUAGE ----------------
lang = "EN"
sound_on = True
texts = {
   "EN": {
       "start": "START",
       "settings": "SETTINGS",
       "help": "HELP",
       "restart": "RESTART",
       "coins": "Coins",
       "back": "BACK",
       "sound": "SOUND"
   },
   "RU": {
       "start": "СТАРТ",
       "settings": "НАСТРОЙКИ",
       "help": "ОБУЧЕНИЕ",
       "restart": "РЕСТАРТ",
       "coins": "Монеты",
       "back": "НАЗАД",
       "sound": "ЗВУК"
   }
}
# ---------------- LOAD ----------------
def load(path, size, angle=0):
   img = pygame.image.load(path).convert_alpha()
   img = pygame.transform.scale(img, size)
   if angle:
       img = pygame.transform.rotate(img, angle)
   return img
car_img = load("images/mercedes.png",(100,70),-90)
crash_img = load("images/crashed_mercedes.png",(500,800))
road_img = load("images/road.png",(500,800))
traffic_imgs = [
   load("images/traffic_car1.png",(100,70),90),
   load("images/traffic_car2.png",(100,70),90),
   load("images/traffic_car3.png",(100,70),90)
]
coin_img = load("images/coin.png",(30,30))
# ---------------- SOUND ----------------
def snd(path):
   return pygame.mixer.Sound(path) if os.path.exists(path) else None
engine = snd("sounds/engine.wav")
coin_s = snd("sounds/coin.wav")
crash_s = snd("sounds/crash.wav")
def play_engine():
   if engine and sound_on:
       engine.play(-1)
def stop_engine():
   if engine:
       engine.stop()
play_engine()
# ---------------- PLAYER ----------------
player = MyCar((250,650), car_img)
roads = pygame.sprite.Group(Road(road_img,0,0), Road(road_img,0,-800))
traffic = pygame.sprite.Group()
coins = pygame.sprite.Group()
SPAWN_T = pygame.USEREVENT+1
SPAWN_C = pygame.USEREVENT+2
pygame.time.set_timer(SPAWN_T,1200)
pygame.time.set_timer(SPAWN_C,1500)
state = "menu"
score = 0
# ---------------- SPAWN ----------------
def spawn_t():
   img = random.choice(traffic_imgs)
   x = random.randint(60,440)
   traffic.add(TrafficCar(img,(x,-100),random.randint(5,10),player))
def spawn_c():
   x = random.randint(60,440)
   coins.add(Coin(coin_img,x,-50))
# ---------------- RESTART ----------------
def restart():
   global state, score
   score = 0
   traffic.empty()
   coins.empty()
   player.rect.center = (250,650)
   play_engine()
   state = "game"
running = True
while running:
   clock.tick(60)
   for e in pygame.event.get():
       if e.type == pygame.QUIT:
           running = False
       if state == "game":
           if e.type == SPAWN_T: spawn_t()
           if e.type == SPAWN_C: spawn_c()
       if e.type == pygame.MOUSEBUTTONDOWN:
           x,y = e.pos
           if state=="menu":
               if 150<x<350 and 250<y<310: state="game"
               if 150<x<350 and 330<y<390: state="settings"
               if 150<x<350 and 410<y<470: state="help"
           elif state=="settings":
               if 150<x<350 and 250<y<300:
                   lang = "RU" if lang=="EN" else "EN"
               if 150<x<350 and 320<y<370:
                   sound_on = not sound_on
                   if not sound_on:
                       stop_engine()
                   else:
                       play_engine()
               if 150<x<350 and 420<y<470:
                   state="menu"
           elif state=="game_over":
               if 150<x<350 and 450<y<510:
                   restart()
   # ---------------- GAME ----------------
   if state=="game":
       screen.fill((0,0,0))
       keys = pygame.key.get_pressed()
       # 🔥 РЕАЛЬНАЯ СКОРОСТЬ ИГРЫ
       if keys[pygame.K_LSHIFT]:
           game_speed = 10   # ускорение
       elif keys[pygame.K_LCTRL]:
           game_speed = 2    # тормоз
       else:
           game_speed = 5    # обычная
       player.move(7)  # машина двигается отдельно
       # ⬇️ ВСЁ УСКОРЯЕМ / ТОРМОЗИМ
       for r in roads:
           r.rect.y += game_speed
           if r.rect.y >= 800:
               r.rect.y = -800
       for t in traffic:
           t.rect.y += game_speed
       for c in coins:
           c.rect.y += game_speed
       roads.draw(screen)
       traffic.draw(screen)
       coins.draw(screen)
       player.draw(screen)
       # COINS
       for c in coins:
           if player.rect.colliderect(c.rect):
               score += 1
               if coin_s and sound_on:
                   coin_s.play()
               c.kill()
       # CRASH
       if player.crash(crash_s if sound_on else None, traffic):
           stop_engine()
           state="game_over"
       font = pygame.font.Font(None,36)
       screen.blit(font.render(f"{texts[lang]['coins']}: {score}",True,(255,255,255)),(20,20))
       screen.blit(font.render(f"Speed: {game_speed}",True,(255,255,255)),(20,60))
   # ---------------- MENU ----------------
   elif state=="menu":
       screen.fill((0,0,0))
       f = pygame.font.Font(None,60)
       screen.blit(f.render(texts[lang]["start"],True,(255,255,255)),(180,250))
       screen.blit(f.render(texts[lang]["settings"],True,(255,255,255)),(150,330))
       screen.blit(f.render(texts[lang]["help"],True,(255,255,255)),(190,410))
   # ---------------- SETTINGS ----------------
   elif state=="settings":
       screen.fill((40,40,40))
       f = pygame.font.Font(None,50)
       screen.blit(f.render(f"LANG: {lang}",True,(255,255,255)),(140,250))
       screen.blit(f.render(f"{texts[lang]['sound']}: {'ON' if sound_on else 'OFF'}",True,(255,255,255)),(120,320))
       screen.blit(f.render(texts[lang]["back"],True,(255,255,255)),(180,420))
   # ---------------- HELP ----------------
   elif state=="help":
       screen.fill((20,20,20))
       f = pygame.font.Font(None,40)
       screen.blit(f.render("ARROWS MOVE",True,(255,255,255)),(120,300))
       screen.blit(f.render("SHIFT = BOOST",True,(255,255,255)),(120,350))
       screen.blit(f.render("CTRL = BRAKE",True,(255,255,255)),(120,400))
   # ---------------- GAME OVER ----------------
   else:
       screen.blit(crash_img,(0,0))
       f = pygame.font.Font(None,60)
       screen.blit(f.render("CRASHED",True,(255,0,0)),(140,300))
       # 🔥 КНОПКА RESTART
       screen.blit(f.render(texts[lang]["restart"],True,(255,255,255)),(150,450))
   pygame.display.flip()
pygame.quit()