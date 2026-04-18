from tabulate import tabulate

class Personnage :
    def __init__ (self,nom,classe,niveau,points_de_vie):
        self.nom = nom
        self.classe = classe
        self.niveau = niveau
        self.points_de_vie = points_de_vie
        

    def afficher_info(self):
        print(f"Nom: {self.nom}")  
        print(f"Classe: {self.classe}")
        print(f"Niveau: {self.niveau}")
        print(f"Points de vie: {self.points_de_vie}")
       

    def attaquer(self,cible):
        print(f"{self.nom} attaque {cible.nom}!")
        degats = self.points_de_vie * 2
        cible.subir_degats(degats)

    def subir_degats(self,degats):
        self.points_de_vie -= degats
        print(f"{self.nom} subit {degats} points de degats!")

