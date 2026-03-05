from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import random

app = Ursina(fullscreen=True)

Sky(texture='achtergrond.png')

score = 0
blocks = []

score_text = Text(
    text=f"niveau: {score}",
    position=(-0.65, 0.45),
    scale=1,
    origin=(0, 0),
    background=True
)

start = Entity(model='cube', scale=(2, 1, 2), color=color.red, collider='box', x=0, z=0)
finish = Entity(model='cube', scale=(2, 2.5, 0.5), texture="bitcrushfanclubposter9.png", collider='box', x=0, z=40)

water = Entity(
    model=Plane(subdivisions=(2, 8)),
    scale=100,
    color=color.blue,
    texture='water.png',
    y=-40,
    z=50,
    collider='box'
)

def generate_blocks():
    global score
    current_z = 2  
    
    for i in range(6 + score):
        for _ in range(2): 
            x = random.randrange(-6, 7, 3)
            if score < 5:
                y = 0
            elif score < 10:
                y = random.randrange(-1,1,1)
            else:
                y = random.randrange(-1,3,1)
            block = Entity(
                model='cube',
                scale=(2, 1, 2),
                color=color.pink,
                texture='stone.jpg',
                collider='box',
                x=x,
                z=current_z,
                y=y
            )
            blocks.append(block)
        
        current_z += 2
    
    finish.z = current_z + 2

def reset_game_state():
    global blocks

    for b in blocks:
        destroy(b)
    blocks.clear()

    generate_blocks()

    player.position = (0, 5, 0)
    mouse.locked = True

def win():
    global score
    score += 1
    score_text.text = f"niveau: {score}"
    message_text.text = "VOLGEND NIVEAU!!!!"
    invoke(setattr, message_text, 'text', '', delay=2)
    reset_game_state()

def lose(reason="JE HEBT VERLOREN"):
    message_text.text = reason
    invoke(setattr, message_text, 'text', '', delay=2)
    reset_game_state()

player = FirstPersonController(position=(0, 5, 0))
player.jump_height = 3

message_text = Text(
    text='',
    origin=(0, 0),
    scale=2,
    position=(0, 0.3)
)

def input(key):
    if key == 'r':
        reset_game_state()
    if key == 'escape':
        application.exit()

def update():
    if player.y < -1.5:
        lose("AU!")

    dist = (player.position - finish.position).length()
    if dist < 2:
        win()

    hit_info = player.intersects()
    if hit_info.hit:
        if hit_info.entity in blocks and hit_info.entity.enabled:
            e = hit_info.entity
            invoke(e.fade_out, duration=0.3)
            invoke(setattr, e, 'enabled', False, delay=0.4)

generate_blocks()

app.run()