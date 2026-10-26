import pygame
import random
import time
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("cool runaway game")
clock=pygame.time.Clock()
player_image = pygame.image.load("player.png")
player_image = pygame.transform.scale(player_image, (50, 50))
enemy_image = pygame.image.load("enemy.png")
enemy_image = pygame.transform.scale(enemy_image, (50, 50))
coin_image = pygame.image.load("coin.png")
coin_image = pygame.transform.scale(coin_image, (20, 20))
coin = pygame.Rect(random.randint(50, 750), random.randint(50, 550), 20, 20)
spider_king_image = pygame.image.load("spiderking.png")
spider_king_image = pygame.transform.scale(spider_king_image, (100, 100))
spiderking = pygame.Rect(600, 280, 100, 100)
sword_image = pygame.image.load("sword.png")
sword_image = pygame.transform.scale(sword_image, (20,20))
sword = pygame.Rect(50, -50, 20, 20)
baby_image = pygame.image.load("spiderbabies.png")
baby_image = pygame.transform.scale(baby_image, (30, 30))
baby = pygame.Rect(600, 280, 30, 30)
bush_image = pygame.image.load("bush.png")
bush1_image = pygame.transform.scale(bush_image, (75, 75))
bush2_image = pygame.transform.scale(bush_image, (75, 75))
bush3_image = pygame.transform.scale(bush_image, (75, 75))
bush1 = pygame.Rect(random.randint(75, 725), random.randint(75, 525), 75, 75)
bush2 = pygame.Rect(random.randint(75, 725), random.randint(75, 525), 75, 75)
bush3 = pygame.Rect(random.randint(75, 725), random.randint(75, 525), 75, 75)
sword_collected = False
end_function = False
king_spider_health = 900
king_before = 900
player = pygame.Rect(50, 50, 50, 50)
enemy = pygame.Rect(750, 550, 50, 50)
spot_of_interest = pygame.Rect(random.randint(0, 800), random.randint(0, 600), 1, 1)
flying = False
running = True
ecount = False
hidden_frame = 0
score = 0
endx = 50
endy = random.randint(30, 570)
boss_fight = False
hide_count = 0
loss = False
dead_bite = False
hidden = False
eaten_by_bugs = False
boss_health = 900
spot_of_interest_achieved = False
font = pygame.font.Font(None, 36)
subfont = pygame.font.Font(None, 30)
biting = False
biting_count = 0
t = 0
eticks = 0
parry_t = 0
player_correct = False
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if hidden:
        hidden_frame += 1
    if not hidden and hidden_frame > 0:
        hidden_frame -= 0.3

    keys = pygame.key.get_pressed()
    if not loss and not boss_fight:
        if keys[pygame.K_LEFT]:
            player.x -= 5
        if keys[pygame.K_RIGHT]:
            player.x += 5
        if keys[pygame.K_UP]:
            player.y -= 5
        if keys[pygame.K_DOWN]:
            player.y += 5
        if not hidden:
            if enemy.x < player.x:
                enemy.x += 2
            if enemy.x > player.x:
                enemy.x -= 2
            if enemy.y < player.y:
                enemy.y += 2
            if enemy.y > player.y:
                enemy.y -= 2

        if hidden:
            if spot_of_interest_achieved == True:
                spot_of_interest_achieved = False
                pygame.draw.rect(screen, (255, 0, 0), spot_of_interest)
            if not spot_of_interest_achieved:
                if spot_of_interest.x > enemy.x:
                    enemy.x += 1.3
                if spot_of_interest.x < enemy.x:
                    enemy.x -= 1.3
                if spot_of_interest.y < enemy.y:
                    enemy.y -= 1.3
                if spot_of_interest.y > enemy.y:
                    enemy.y += 1.3
                if enemy.colliderect(spot_of_interest):
                    spot_of_interest_achieved = True
                    spot_of_interest.y = random.randint(0, 600)
                    spot_of_interest.x = random.randint(0, 800)

    def quadratic_bezier(start, control, end, t):
        x = (1 - t) ** 2 * start[0] + 2 * (1 - t) * t * control[0] + t ** 2 * end[0]
        y = (1 - t) ** 2 * start[1] + 2 * (1 - t) * t * control[1] + t ** 2 * end[1]
        return x, y


    screen.fill((20, 90, 90))
    player.clamp_ip(screen.get_rect())
    if boss_fight:
        if not player_correct:
            player.x = 50
            player.y = 280
            player_correct = True
        if sword_collected and not dead_bite:
            if keys[pygame.K_UP]:
                player.y -= 5
            if keys[pygame.K_DOWN]:
                player.y += 5
        screen.fill((30, 30, 30))
        screen.blit(spider_king_image, spiderking)
        screen.blit(player_image, player)

        if sword.colliderect(player):
            sword_collected = True

        if not sword_collected:
            if sword.y < player.y:
                sword.y += 1
            screen.blit(sword_image, sword)
        if sword_collected:
            screen.blit(sword_image, (player.x + 40, player.y + 20))
            held_sword = pygame.Rect(player.x + 40, player.y + 20, 20, 20)
            def spider_logic(flying, t, parry_t, biting, dead_bite, biting_count, endx, endy, king_spider_health, end_function, king_before, ecount, eticks):



                king_before = king_spider_health
                end_function = False
                if not flying:
                    if t < 1:

                        t = min(t + 0.01, 1)

                        baby.x, baby.y = quadratic_bezier(
                            (600, 280),
                            (300, 140),
                            (endx, endy),
                            t
                        )



                    else:
                        if not dead_bite:
                            if baby.y < player.y:
                                baby.y += 2
                            elif baby.y > player.y:
                                baby.y -= 2

                    if baby.colliderect(held_sword) and keys[pygame.K_e]:
                        flying = True
                        parry_t = 0
                    if baby.colliderect(player) and not flying and t >= 1:
                        biting = True
                    if biting:
                        biting_count += 1

                        if keys[pygame.K_e]:
                            if ecount == False:
                                for event in pygame.event.get():
                                    if event.type == pygame.KEYDOWN:
                                        if event.key != pygame.K_e:
                                            flying = True
                                            parry_t = 0
                            ecount = True

                        if ecount:
                            eticks += 1
                        if eticks == 60:
                            ecount = False
                            eticks = 0
                    if not biting:
                        biting_count = 0
                    if biting_count == 20:
                        dead_bite = True

                    if dead_bite:
                        screen.fill((0, 0, 0))
                        text = font.render(f"YOU LOSE! Score:{score}", True, (255, 0, 0))
                        screen.blit(text, (250, 280))
                        time.sleep(0.5)
                        subtext = subfont.render(f"You were bitten by la spider", True, (130, 0, 0))
                        screen.blit(subtext, (250, 350))





                else:
                    parry_t = min(parry_t + 0.02, 1)

                    baby.x, baby.y = quadratic_bezier(
                        (baby.x, baby.y), (450, 140), (600, 280), parry_t
                    )
                if parry_t == 1:
                    if not end_function:
                        king_spider_health -= 30
                    end_function = True
                screen.blit(baby_image, baby)
                return flying, t, parry_t, biting, dead_bite, biting_count, endx, endy, king_spider_health, end_function, king_before, ecount, eticks


            flying, t, parry_t, biting, dead_bite, biting_count, endx, endy, king_spider_health, end_function, king_before, ecount, eticks = spider_logic(
                flying, t, parry_t, biting, dead_bite, biting_count, endx, endy, king_spider_health, end_function, king_before, ecount, eticks
            )
            if king_before - king_spider_health == 30 and not dead_bite and king_spider_health >= 0:
                flying = False
                t = 0
                parry_t = 0
                biting = False
                biting_count = 0
                end_function = False
                print(king_spider_health)
                endx = 50
                endy = random.randint(0, 570)
            if king_spider_health == 0:
                boss_fight = False
                hide_count = 0

    else:
        screen.blit(player_image, player)
        screen.blit(bush1_image, bush1)
        screen.blit(bush2_image, bush2)
        screen.blit(bush3_image, bush3)
        screen.blit(enemy_image, enemy)
        screen.blit(coin_image, coin)

    if hidden and not was_hidden:
        hide_count += 1

    was_hidden = hidden

    if hide_count == 100:
        boss_fight = True
    if hidden_frame > 90 and hidden_frame < 130:
        text = font.render("The bugs are biting!", True,  (130, 0, 0))
        screen.blit(text, (player.x, player.y))
    if hidden_frame > 180 and not boss_fight:
        eaten_by_bugs = True
    text = font.render(f"Score: {score}", True, (0, 0, 0))
    screen.blit(text, (50, 50))
    if enemy.colliderect(player) or eaten_by_bugs and not boss_fight:
        screen.fill((0, 0, 0))
        text = font.render(f"YOU LOSE! Score:{score}", True, (255, 0, 0))
        screen.blit(text, (250, 280))
        if eaten_by_bugs:
            subtext = subfont.render(f"You were eaten by bugs!", True, (130, 0, 0))
            screen.blit(subtext, (250, 350))
        else:
            subtext = subfont.render(f"You got caught!", True, (130, 0 ,0))
            screen.blit(subtext, (250, 350))
        loss = True
    hidden = (
            player.colliderect(bush1)
            or player.colliderect(bush2)
            or player.colliderect(bush3)
    )
    if player.colliderect(coin):
        score += 1
        coin.x = random.randint(50, 750)
        coin.y = random.randint(50, 550)
    clock.tick(60)
    pygame.display.flip()
pygame.quit()