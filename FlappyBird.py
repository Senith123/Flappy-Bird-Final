import pygame
import random
pygame.init()
#set dimensions of the screen
screen = pygame.display.set_mode((1450,600))
ground = pygame.image.load("ground.png")
ground = pygame.transform.scale(ground,(1500,200))
background = pygame.image.load("flappybirdbg.png")
background = pygame.transform.scale(background,(1500,600))
bird1 = pygame.image.load("flappybird.png")
bird2 = pygame.image.load("flappybird2.png")
bird3 = pygame.image.load("flappybird3.png")
images = [bird1,bird2,bird3]
groundx = 0
game = True
flying = False
pipegap = 150
pipefreq = 1000
score = 0
font = pygame.font.SysFont("agency fb",36)
text=font.render(f"Score:{score}",True,(255,255,255))
lastpipe = pygame.time.get_ticks() - pipefreq
class Pipe(pygame.sprite.Sprite):
    def __init__(self,x,y,pos):
        super().__init__()
        self.x = x
        self.y = y
        self.image = pygame.image.load("pipe.png")
        self.rect = self.image.get_rect()
        self.passed = False
        if pos == 1:
            self.image = pygame.transform.flip(self.image,False,True)
            self.rect.bottomleft = x,y - (pipegap/2)
        if pos == -1:
            self.rect.topleft = x,y + (pipegap/2)
    def update(self):
        self.rect.x -= 10
        if self.rect.x < -100:
            self.kill()
class Bird(pygame.sprite.Sprite):
    def __init__(self,x,y):
        super().__init__()
        self.x = x
        self.y = y
        self.index = 0
        self.counter = 0
        self.images = images
        self.image = images[self.index]
        self.rect = self.image.get_rect()
        self.rect.center = self.x, self.y
        self.velocity = 0
        self.pressed = False
    def update(self):
        if flying == True:
            self.velocity += 0.1
            if self.rect.bottom < 550:
                self.rect.y += self.velocity
        if game == True:
            keys = pygame.key.get_pressed()    
            if keys[pygame.K_SPACE] and self.pressed == False:
                self.pressed = True
                self.velocity = -3.5
            if not keys[pygame.K_SPACE]:
                self.pressed = False
            self.counter += 1
            if self.counter > 5:
                self.counter = 0
                self.index += 1
                if self.index >= 3:
                    self.index = 0
            self.image = images[self.index]
birdgroup = pygame.sprite.Group()  
pipegroup = pygame.sprite.Group()     
flappy = Bird(50,225)
birdgroup.add(flappy)
clock = pygame.time.Clock()
run = True
while run:
    clock.tick(60)
    screen.blit(background,(0,0))
    screen.blit(ground,(groundx,500))
    text=font.render(f"Score : {int(score)}",True,(255,255,255))
    screen.blit(text,(710,50))
    birdgroup.update()
    birdgroup.draw(screen)
    pipegroup.draw(screen)
    if flappy.rect.bottom > 530:
        game = False
        flying = False
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and flying == False and game == True:
                flying = True
            if event.key == pygame.K_r and game == False:
                score = 0
                text=font.render(f"Score : {int(score)}",True,(255,255,255))
                game = True
                flying = True
                pipegroup.empty()
                flappy.rect.x = 50
                flappy.rect.y = 225
    if pygame.sprite.groupcollide(birdgroup,pipegroup,False,False):
        game = False
    if game == True and flying == True:
        timenow = pygame.time.get_ticks()
        if timenow - lastpipe > pipefreq:
            pipeh = random.randint(-100,100)
            bpipe = Pipe(1450,300+pipeh,-1)
            tpipe = Pipe(1450,300+pipeh,1)
            pipegroup.add(bpipe)
            pipegroup.add(tpipe)
            lastpipe = timenow
        groundx -= 5
        if abs(groundx) > 10:
            groundx = 0
        pipegroup.update()   
        for pipe in pipegroup:
            print(pipe.rect.right,flappy.rect.left)
            if not pipe.passed and pipe.rect.right < flappy.rect.left:
                print('Yes')
                print(pipe.rect.right,flappy.rect.left)
                score += 0.5
                text=font.render(f"Score : {int(score)}",True,(255,255,255))
                pipe.passed = True
    pygame.display.update()
