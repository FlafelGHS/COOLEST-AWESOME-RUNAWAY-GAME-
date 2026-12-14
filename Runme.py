import pygame
import random
import time
import math
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("cool runaway game")
clock=pygame.time.Clock()
bills_portal_image = pygame.image.load("DungeonPortal.png")
bills_portal_image = pygame.transform.scale(bills_portal_image, (70, 70))
bills_portal = pygame.Rect(50, 300, 40, 30)
big_bill_image = pygame.image.load("BigBill.png")
big_bill_image = pygame.transform.scale(big_bill_image, (200, 200))
big_bill = pygame.Rect(600, 280, 200, 200)
big_bill_eat_image = pygame.image.load("BergymealBigBill.png")
big_bill_eat_image = pygame.transform.scale(big_bill_eat_image, (200, 200))
big_bill_rolling_image = pygame.image.load("BigBillRolling.png").convert_alpha()
big_bill_rolling_image = pygame.transform.scale(big_bill_rolling_image, (200, 200))
big_bill_last_roll = 0
big_bill_cooldown = 10000
big_roll_duration = 1000
big_roll_start = 0
big_bill_last_eat = 0
big_bill_eat_start = 0
big_bill_eat_cooldown = 100000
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
lava = pygame.Rect(0, 550, 800, 50)
pillar = pygame.Rect(0, 300, 60, 300)
pillar3 = pygame.Rect(350, 300, 60, 300)
pillar4 = pygame.Rect(500, 250, 60, 350)
pillar5 = pygame.Rect(740, 280, 60, 320)
sword_collected = False
end_function = False
finish_set = False
bean = False
big_rolling = False
king_spider_health = 900
king_before = 900
player = pygame.Rect(50, 50, 50, 50)
enemy = pygame.Rect(750, 550, 50, 50)
spot_of_interest = pygame.Rect(random.randint(0, 800), random.randint(0, 600), 1, 1)
flying = False
running = True
ecount = False
king_spider_defeated = False
dungeon_entered = False
hidden_frame = 0
score = 0
endx = 50
endy = random.randint(30, 570)
boss_fight = False
big_boss_fight = False
still_rolling = False
hide_count = 0
loss = False
dead_bite = False
hidden = False
eaten_by_bugs = False
player_velocity_y = 0
gravity = 0.4
jump_strength = -8
on_ground = False
boss_health = 900
big_bill_eating_amount = 3
big_bill_health = 800
spot_of_interest_achieved = False
font = pygame.font.Font(None, 36)
subfont = pygame.font.Font(None, 30)
biting = False
biting_count = 0
true_false = False
borgy = False
big_eating = False
t = 0
eticks = 0
parry_t = 0
player_correct = False
last_hit = 0
chomp = False
last_big_blow = 0
last_block = 0
block_shock = False
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if hidden:
        hidden_frame += 1
    if not hidden and hidden_frame > 0:
        hidden_frame -= 0.3

    keys = pygame.key.get_pressed()
    if not loss and not boss_fight and not dungeon_entered:
        if keys[pygame.K_LEFT]:
            player.x -= 5
        if keys[pygame.K_RIGHT]:
            player.x += 5
        if keys[pygame.K_UP]:
            player.y -= 5
        if keys[pygame.K_DOWN]:
            player.y += 5
        if not hidden and not big_boss_fight:
            if enemy.x < player.x:
                enemy.x += 2
            if enemy.x > player.x:
                enemy.x -= 2
            if enemy.y < player.y:
                enemy.y += 2
            if enemy.y > player.y:
                enemy.y -= 2

        if hidden and not big_boss_fight:
            if spot_of_interest_achieved == True:
                spot_of_interest_achieved = False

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
                    spot_of_interest.y = random.randint(0, 600)
                    spot_of_interest.x = random.randint(0, 800)
            pygame.draw.rect(screen, (255, 0, 0), spot_of_interest)


    def quadratic_bezier(start, control, end, t):
        x = (1 - t) ** 2 * start[0] + 2 * (1 - t) * t * control[0] + t ** 2 * end[0]
        y = (1 - t) ** 2 * start[1] + 2 * (1 - t) * t * control[1] + t ** 2 * end[1]
        return x, y

    screen.fill((50, 160, 70))
    player.clamp_ip(screen.get_rect())
    big_bill.clamp_ip(screen.get_rect())
    if big_boss_fight:
        screen.fill((100, 100, 100))
        ticks = 0
        ticksy = 0
        ticksy += 1
        if not true_false:
            player.x = 100
            player.y = 300
            true_false = True

        big_distance = math.dist(player.center, big_bill.center)

        now = pygame.time.get_ticks()
        if not big_rolling and big_distance >= 150 and not big_eating and now - big_bill_last_roll >= big_bill_cooldown:
            big_rolling = True
            big_roll_start = now
        if big_rolling and now - big_roll_start >= big_roll_duration:
            big_rolling = False
            big_bill_last_roll = now
        if big_bill_health <= 400 and not big_rolling and big_bill_eating_amount > 0 and now - big_bill_last_eat >= big_bill_eat_cooldown and big_distance > 150 and not big_eating:
            big_eating = True
            big_bill_eat_start = now
            big_bill_last_eat = now
            big_bill_eating_amount -= 1
            big_bill_health += 150
        if  not big_rolling and not big_eating and now - last_big_blow >= 10000 and big_distance <= 150:
            player.y = random.randint(50, 550)
            player.x = random.randint(50, 750)
            last_big_blow = now
        if big_eating:
            screen.blit(big_bill_eat_image, big_bill)
            big_speed = 0
            if now - big_bill_eat_start >= 1000:
                big_eating = False
        elif big_rolling:
            screen.blit(big_bill_rolling_image, big_bill)
            big_speed = 10
        else:
            screen.blit(big_bill_image, big_bill)
            big_speed = 1
        if block_shock:
            if now - last_block >= 400:
                block_shock = False
        if player.x > big_bill.x:
            big_bill.x += big_speed
        if player.x < big_bill.x:
            big_bill.x -= big_speed
        if player.y < big_bill.y:
            big_bill.y -= big_speed
        if player.y > big_bill.y:
            big_bill.y += big_speed
        if player.colliderect(big_bill):
            if big_rolling:
                if block_shock:
                    big_rolling = False
                    block_shock = False
                elif keys[pygame.K_w] and not chomp and now - last_block >= 2000:
                    last_block = now
                    block_shock = True
                else:
                    chomp = True
            elif keys[pygame.K_e]:
                if now - last_hit >= 500:
                    big_bill_health -= 1
                    last_hit = now
        if chomp:
            screen.fill((0, 0, 0))
            text = font.render(f"YOU LOSE! Score:{score}", True, (255, 0, 0))
            screen.blit(text, (250, 280))
            subtext = subfont.render(f"you were squashed by big billy", True, (130, 0, 0))
            screen.blit(subtext, (250, 350))
            bean = True
        if not bean:
            text = font.render(f"Big Bill Health:{big_bill_health}", True, (255, 0, 0))
            screen.blit(text, (300, 30))
        if big_bill_health <= 0:
            big_boss_fight = False

        screen.blit(player_image, player)
    if dungeon_entered and big_boss_fight:
        blocks = [pillar, pillar3, pillar4, pillar5]
        #pillar 2 is missing cuz i said so
        old_bottom = player.bottom
        player_velocity_y += gravity
        player.y += int(player_velocity_y)

        on_ground = False

        for block in blocks:
            if player.colliderect(block):

                if player_velocity_y > 0 and old_bottom <= block.top:
                    player.bottom = block.top
                    player_velocity_y = 0
                    on_ground = True


                elif player_velocity_y < 0 and player.top < block.bottom:
                    player.top = block.bottom
                    player_velocity_y = 0

        if not loss:
            if keys[pygame.K_LEFT]:
                player.x -= 5
            if keys[pygame.K_RIGHT]:
                player.x += 5
            if keys[pygame.K_SPACE]:
                player.y -= 10
        screen.fill((130, 130, 130))
        pygame.draw.rect(screen, (200, 130, 0), lava)
        for block in blocks:
            pygame.draw.rect(screen, (100, 100, 100), block)
        screen.blit(player_image, player)
        if player.colliderect(lava):
            bean = True
        if bean and not big_boss_fight and entered_dungeon:
            screen.fill((0, 0, 0))
            text = font.render(f"YOU LOSE! Score:{score}", True, (255, 0, 0))
            screen.blit(text, (250, 280))
            subtext = subfont.render(f"you were burned!", True, (130, 0, 0))
            screen.blit(subtext, (250, 350))
            loss = True
        if not finish_set:
            player.x = 0
            player.y = pillar.top - 50
            finish_set = True
        if player.x == 800:
            entered_dungeon = False
            big_boss_fight = True

    if boss_fight and not king_spider_defeated:
        king_spider_defeated = False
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

                        baby.x, baby.y = quadratic_bezier((600, 280),(300, 140),(endx, endy),t)



                    else:
                        if not dead_bite:
                            if baby.y < player.y:
                                baby.y += 2
                            elif baby.y > player.y:
                                baby.y -= 2

                    if baby.colliderect(held_sword) and keys[pygame.K_e]:
                        flying = True
                        parry_t = 0
                    if baby.colliderect(player) and not flying and t >= 1 and not big_boss_fight:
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

                    if dead_bite and not big_boss_fight and boss_fight:
                        screen.fill((0, 0, 0))
                        text = font.render(f"YOU LOSE! Score:{score}", True, (255, 0, 0))
                        screen.blit(text, (250, 280))
                        time.sleep(0.5)
                        subtext = subfont.render(f"You were bitten by la spider", True, (130, 0, 0))
                        screen.blit(subtext, (250, 350))

                else:
                    parry_t = min(parry_t + 0.02, 1)

                    baby.x, baby.y = quadratic_bezier((baby.x, baby.y), (450, 140), (600, 280), parry_t)
                if parry_t == 1:
                    if not end_function:
                        king_spider_health -= 30


                    end_function = True
                screen.blit(baby_image, baby)
                return flying, t, parry_t, biting, dead_bite, biting_count, endx, endy, king_spider_health, end_function, king_before, ecount, eticks


            flying, t, parry_t, biting, dead_bite, biting_count, endx, endy, king_spider_health, end_function, king_before, ecount, eticks = spider_logic(flying, t, parry_t, biting, dead_bite, biting_count, endx, endy, king_spider_health, end_function, king_before, ecount, eticks)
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
                king_spider_health = 900
                king_spider_defeated = True
                boss_fight = False
                hide_count = 0

    elif not dungeon_entered and not boss_fight and not big_boss_fight:
        screen.blit(player_image, player)
        screen.blit(bush1_image, bush1)
        screen.blit(bush2_image, bush2)
        screen.blit(bush3_image, bush3)
        screen.blit(enemy_image, enemy)
        screen.blit(coin_image, coin)
        if king_spider_defeated:
            screen.blit(bills_portal_image, bills_portal)

    if hidden and not was_hidden:
        hide_count += 1
        print(hide_count)

    was_hidden = hidden

    if hide_count == 100 and not dungeon_entered and not boss_fight and not big_boss_fight:
        boss_fight = True
    if hidden_frame > 90 and hidden_frame < 130 and not dungeon_entered and not boss_fight and not big_boss_fight:
        text = font.render("The bugs are biting!", True,  (130, 0, 0))
        screen.blit(text, (player.x, player.y))
    if hidden_frame > 180 and not boss_fight and not big_boss_fight:
        eaten_by_bugs = True
    
        if (enemy.colliderect(player) or eaten_by_bugs) and not boss_fight and not big_boss_fight and not dungeon_entered:
            screen.fill((0, 0, 0))
            text = font.render(f"YOU LOSE! Score:{score}", True, (255, 0, 0))
            screen.blit(text, (250, 280))
            loss = True
        if eaten_by_bugs:
            subtext = subfont.render(f"You were eaten by bugs!", True, (130, 0, 0))
            screen.blit(subtext, (250, 350))
        else:
            if not big_boss_fight:
                subtext = subfont.render(f"You got caught!", True, (130, 0 ,0))
                screen.blit(subtext, (250, 350))
        loss = True
    hidden = (player.colliderect(bush1) or player.colliderect(bush2) or player.colliderect(bush3))
    if player.colliderect(coin):
        score += 1
        coin.x = random.randint(50, 750)
        coin.y = random.randint(50, 550)
    if player.colliderect(bills_portal) and not big_boss_fight and not boss_fight and not dungeon_entered and king_spider_defeated:
        dungeon_entered = True

    clock.tick(60)
    pygame.display.flip()
pygame.quit()