import pygame, sys, time
pygame.init()
from Class_carre import *

taille_fenetre=(800,400)
screen = pygame.display.set_mode(taille_fenetre)
pygame.display.set_caption('Zombie Game')
screen.fill((0,0,0))
carre=Carre(20,(10,10),(255,0,0))
zombie=Carre(20,(770,370),(255, 255, 0))
carre.dessiner(screen)
zombie.dessiner(screen)


start_time = time.time()
font_timer = pygame.font.SysFont(None, 32)


while True:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    """déplacement du personnage"""
    pressed = pygame.key.get_pressed()

    if pressed[pygame.K_LEFT]:
        carre.deplacer((-1,0),taille_fenetre)

    if pressed[pygame.K_RIGHT]:
        carre.deplacer((1,0),taille_fenetre)

    if pressed[pygame.K_DOWN]:
        carre.deplacer((0,1),taille_fenetre)

    if pressed[pygame.K_UP]:
        carre.deplacer((0,-1),taille_fenetre)

    """déplacement du zombie"""
    if carre.get_position()[0]<zombie.get_position()[0]:
        zombie.deplacer((-0.75,0),taille_fenetre)

    if carre.get_position()[0]>zombie.get_position()[0]:
        zombie.deplacer((0.75,0),taille_fenetre)

    if carre.get_position()[1]<zombie.get_position()[1]:
        zombie.deplacer((0,-0.75),taille_fenetre)

    if carre.get_position()[1]>zombie.get_position()[1]:
        zombie.deplacer((0,0.75),taille_fenetre)


    # Calcul du temps écoulé
    elapsed_time = time.time() - start_time
    minutes = int(elapsed_time // 60)
    seconds = int(elapsed_time % 60)

    pygame.time.delay(3)
    screen.fill((30, 30, 180))
    carre.dessiner(screen)
    zombie.dessiner(screen)
    
    # Afficher le temps en haut de l'écran
    timer_text = font_timer.render(f"Time: {minutes:02}:{seconds:02}", True, (255, 255, 255))
    screen.blit(timer_text, (taille_fenetre[0]/2-50, 10))    
    pygame.display.flip()
    
    # Condition de fin améliorée : collision entre le zombie et le joueur
    player_rect = pygame.Rect(carre.get_position()[0], carre.get_position()[1], carre.get_taille(), carre.get_taille())
    zombie_rect = pygame.Rect(zombie.get_position()[0], zombie.get_position()[1], zombie.get_taille(), zombie.get_taille())

    if player_rect.colliderect(zombie_rect):
        # Calcul final du temps survécu
        elapsed_time = time.time() - start_time
        minutes = int(elapsed_time // 60)
        seconds = int(elapsed_time % 60)

        # Afficher "GAME OVER"
        font = pygame.font.SysFont(None, 72)
        text = font.render("GAME OVER", True, (255, 0, 0))
        text_rect = text.get_rect(center=(taille_fenetre[0] // 2, taille_fenetre[1] // 2 - 30))
        screen.blit(text, text_rect)

        # Afficher temps survécu en dessous
        font_small = pygame.font.SysFont(None, 48)
        survival_text = font_small.render(f"Survival time: {minutes}min {seconds}s", True, (255, 255, 255))
        survival_rect = survival_text.get_rect(center=(taille_fenetre[0] // 2, taille_fenetre[1] // 2 + 30))
        screen.blit(survival_text, survival_rect)

        pygame.display.flip()
        pygame.time.delay(1500)  # Pause 1,5 secondes avant de quitter
        pygame.quit()
        sys.exit()
