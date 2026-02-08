import pgzrun
import random
import pyautogui
import time

WIDTH = 900
HEIGHT = 1000
TITLE = "GALAGA"

PLAYING = 0
GAME_OVER = 1
WIN = 2

game_state = PLAYING

time.sleep(0.5)
pyautogui.press("f11")

direction = 1

crossbow = Actor("crossbow")
crossbow.pos = (WIDTH // 2, HEIGHT - 60)

enemy_pebbles = []
arrows = []

score = 0
speed = 5

ENEMY_SPEED = 2
ENEMY_DROP = 1
FIRE_RATE = 1
enemies = []

def create_enemies():
    e = Actor("person")
    e.x = random.randint(50, WIDTH-50)
    e.y = 0
    enemies.append(e)

def draw():
    screen.clear()
    screen.fill("black")

    if game_state == PLAYING:
        crossbow.draw()
        for e in enemies:
            e.draw()
        for a in arrows:
            a.draw()
        for p in enemy_pebbles:
            p.draw()
        screen.draw.text(f"Score: {score}", (40, 40), color="white")

    elif game_state == WIN:
        screen.draw.text(
            "YOU WIN!",
            center=(WIDTH // 2, HEIGHT // 2),
            fontsize=70,
            color="green"
        )

    elif game_state == GAME_OVER:
        screen.draw.text(
            "GAME OVER",
            center=(WIDTH // 2, HEIGHT // 2),
            fontsize=70,
            color="red"
        )


def enemy_fire():
    if game_state != PLAYING or not enemies:
        return
    
    shooter = random.choice(enemies )
    p = Actor("pebbles")
    p.pos = shooter.pos
    enemy_pebbles.append(p)


clock.schedule_interval(enemy_fire, FIRE_RATE)


def update():
    global direction, game_state, score, enemies, last_enemy_count
    print(len(enemy_pebbles))
    if game_state != PLAYING:
        return

    if keyboard.left:
        crossbow.x = max(50, crossbow.x - speed)
    if keyboard.right:
        crossbow.x = min(WIDTH - 50, crossbow.x + speed)

    if enemies:
        left_edge = min(e.x for e in enemies)
        right_edge = max(e.x for e in enemies)
        if left_edge < 50 or right_edge > WIDTH - 50:
            direction *= -1
    for e in enemies[:]:
        e.x += ENEMY_SPEED * direction
        if e.y > HEIGHT:
            enemies.remove(e)
        e.y += ENEMY_DROP

        if e.colliderect(crossbow):
            game_state = GAME_OVER
            return
    for p in enemy_pebbles[:]:
        p.y += 4
        if p.y > HEIGHT:
            enemy_pebbles.remove(p)
        if p.colliderect(crossbow):
            game_state = GAME_OVER
            return
    for a in arrows[:]:
        a.y -= 6
        if a.y < 0:
            arrows.remove(a)
        for e in enemies[:]:
            if a.colliderect(e):
                arrows.remove(a)
                enemies.remove(e)
                score += 10
                break
        
    for a in arrows:    
        for p in enemy_pebbles[:]:
            arrows.remove(a)                
            enemy_pebbles.remove(p)
            score+=5
            break


def on_key_down(key):
    if game_state == PLAYING and key == keys.SPACE:
        a = Actor("arrow")
        a.pos = (crossbow.x, crossbow.y - 50)
        arrows.append(a)

clock.schedule_interval(create_enemies, 1.0)
pgzrun.go()
