import sys
import random

from GestionnaireDeJeu import *
from GestionnaireDePartie import *

from utils import *
from strategies.PlusForteRécompenseCumulée import *
from strategies.MajoritéSimple import *

matricePoint = [
    [1,0],
    [0,1]
]

matricePointAsym = [
    [1,0],
    [0,1]
]

def main(argv):
    matrice = 0
    seed = None
    nbTourMax = 100
    log = False
    nbJoueurs = 100
    regleId = 0

    if len(argv) > 1:
        log = argv[1] == "True"
    if len(argv) > 2:
        matrice = int(argv[2])
    if len(argv) > 3:
        regleId = int(argv[3])
    if len(argv) > 4:
        nbTourMax = int(argv[4])
    if len(argv) > 5:
        nbJoueurs = int(argv[5])
    if len(argv) > 6:
        seed = int(argv[6])

    if seed == None:
        seed = random.randint(100000, 999999)
    print("Seed actuelle :", seed)
    rng = random.Random(seed)

    match matrice:
        case 0:
            matriceChosen = matricePoint
            print("1 si égalité, 0 sinon")
        case 1:
            matriceChosen = matricePointAsym
            print("2 si égalité avec bleu et 1 avec rouge, 0 sinon")
        case _:
            print("Matrice score introuvable")

    match regleId:
        case 0:
            regle = "PlusForteRécompenseCumulée"
            print("Règle choisie : PlusForteRécompenseCumulée")
        case 1:
            regle = "MajoritéSimple"
            print("Règle choisie : MajoritéSimple")
        case _:
            print("Règle introuvable")

    ####################################################################
    ########################        MAIN        ########################
    ####################################################################
    
    # creerJoueurs(nbJoueurs, rng)
    # jeu = GestionnaireDeJeu(joueurs, nbTourMax, rng, matriceChosen, log) 
    # res, nbTour =jeu.start()

    # print("Partie terminée après", nbTour, "tours")
    # if res == "Converge":
    #     print("La partie n'a pas convergé vers un gagnant")
    # else: 
    #     print("La partie a convergé vers le gagnant :", res)

    testGagnantNJeux(10, nbJoueurs, nbTourMax, matriceChosen, rng, regle)

if __name__ == "__main__":
  main(sys.argv)