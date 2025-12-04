import pgzrun, random, pyautogui, time
WIDTH,HEIGHT=pyautogui.size()
TITLE="Tom & Jerry"
jerry1="jerry.png"
jerry2="jerry2.png"
jerryimg=jerry1
Jerry=Actor(jerryimg)
Jerry.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)

gameover=False
score=0
Tom=Actor("tom.jpeg")
Tom.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)

def draw():
    if gameover==False:
        screen.blit("bgforest.png",(0,0))
        Tom.draw()
        Jerry.draw()
        screen.draw.text(f"score={score}",(50,50))
    else:
        screen.clear()

        m=""
        screen.draw.text("Game Over",center=(WIDTH/2,HEIGHT/2),fontsize=120)
        if score<50:
            m="Better luck next time :("
        elif score<100:
            m="Great job!"
        else:
            m="WOW! YOUR'E AMAZING! :)"
        screen.draw.text(m,(WIDTH/2,HEIGHT/3),fontsize=50)

def update():
    global score,jerryimg

    if jerryimg==jerry1:
        jerryimg=jerry2
    elif jerryimg==jerry2:
        jerryimg=jerry1
    Jerry.image=jerryimg
    if keyboard.up:
        Tom.y-=10
    if keyboard.down:
        Tom.y+=10
    if keyboard.right:
        Tom.x+=10
    if keyboard.left:
        Tom.x-=10
    
    if Tom.colliderect(Jerry):
        Tom.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
        print("Good Job!!!")
        score+=10
    
    if random.randint(1,50)<6:
        r=random.randint(1,4)
        if r==1:
            jerryup()
        elif r==2:
            jerrydown()
        elif r==3:
            jerryleft()
        elif r==4:
            jerryright()

# def on_key_down(key):
#     print(key)
#     if key==keys.RIGHT:
#         Tom.x+=10
        
# def move_jerry():
    # Jerry.pos=random.randint(50,WIDTH-50),random.randint(50,HEIGHT-50)
    # Jerry.pos=Jerry.x+(random.randint(-10,10)),Jerry.y+(random.randint(-10,10))

def jerryup():
    Jerry.y-=50

def jerrydown():
    Jerry.y+=50

def jerryleft():
    Jerry.x-=50

def jerryright():
    Jerry.x+=50


def over():
    global gameover
    gameover=True



# clock.schedule_interval(move_jerry)
clock.schedule(over,30.0)
pgzrun.go()