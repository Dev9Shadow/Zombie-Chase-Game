import pygame, sys
pygame.init()

class Carre:
    def __init__(self,taille,position,couleur):
        """
        """
        self.p=position
        self.t=taille
        self.c=couleur

    def get_taille(self):
        return self.t

    def get_position(self):
        return self.p

    def get_couleur(self):
        return self.c

    def mod_couleur(self,nouvelle_couleur):
        self.c=nouvelle_couleur

    def mod_position(self,nouvelle_position):
        self.p=nouvelle_position

    def mod_taille(self,nouvelle_taille):
        self.t=nouvelle_taille

    def deplacer(self,deplacement,limit):
        """
        limit = tuple comportant la taille de la fenetre.
        """
        nouveau_x=self.get_position()[0]+deplacement[0]
        nouveau_y=self.get_position()[1]+deplacement[1]
        if nouveau_x>=0 and nouveau_y>=0 and nouveau_x<=limit[0]-self.t and nouveau_y<=limit[1]-self.t:
            coordonnee=(nouveau_x,nouveau_y)
            self.mod_position(coordonnee)

    def dessiner(self,objet):
        pygame.draw.rect(objet , self.c, (self.get_position()[0] ,self.get_position()[1] ,self.t ,self.t), 0)
        pygame.draw.rect(objet , (0,0,0), (self.get_position()[0] ,self.get_position()[1] ,self.t ,self.t), 1)