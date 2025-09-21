from pygame import *
from random import randint

win_width = 700
win_height = 500
display.set_caption("Ping-Pong by Faisal")
window = display.set_mode((win_width, win_height))
background = transform.scale(image.load('galaxy.jpg'), (win_width, win_height))
clock = time.Clock()

class Gamesprite(sprite.Sprite):
    def __init__(self, image_obj, cor_x, cor_y, size_x, size_y, speed):
        sprite.Sprite.__init__(self)
        self.speed = speed
        self.image = transform.scale(image.load(image_obj), (size_x, size_y))
        self.rect = self.image.get_rect()
        self.rect.x = cor_x
        self.rect.y = cor_y
    
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(Gamesprite):
    def update_l(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_height:
            self.rect.y += self.speed
    
    def update_r(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < win_height:
            self.rect.y += self.speed

img_racket = 'racket.png'
img_ball = 'tenis_ball.png'
racket1 = Player(img_racket, 0, 250, 50, 150, 4)
racket2 = Player(img_racket, 650, 250, 50, 150, 4)
ball = Gamesprite(img_ball, 350, 250, 50, 50, 4)

run = True
selesai = False
while run:

    for e in event.get():
        if e.type == QUIT:
            run = False

    if selesai != True:
        window.blit(background, (0,0))
        racket1.reset()
        racket2.reset()
        ball.reset()

        racket1.update_l()
        racket2.update_r()
    
    display.update()
    clock.tick(50)
