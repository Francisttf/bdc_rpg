from Personnage import Personnage
from tabulate import tabulate


#Exemple d'utilisation de la classe personage
joueur1 = Personnage("Aragorn","Guerrier",10,100,)
joueur2 = Personnage("Gandalf","Magicien",10,80)
joueur1.afficher_info()
joueur2.afficher_info()

joueur1.attaquer(joueur2)
joueur2.afficher_info()
