import sys
import random

from GestionnaireDeJeu import *
from GestionnaireDePartie import *

from utils import *

from regles.PlusForteRécompenseCumulée import *
from regles.MajoriteSimple import *
from regles.PoissonRouge import *
from regles.MajoriteSimple import *

matricePoint = [
    [1,0],
    [0,1]
]

matricePointAsym = [
    [1,0],
    [0,2]
]

def main(argv):
    matrice = 0
    seed = None
    nbTourMax = 100
    log = False
    nbJoueurs = 100
    regleId = 0
    nbPartie = 100
    nbRep = 1

    if len(argv) > 1:
        log = argv[1] == "True"
    if len(argv) > 2:
        regleId = int(argv[2])
    if len(argv) > 3:
        nbTourMax = int(argv[3])
    if len(argv) > 4:
        nbJoueurs = int(argv[4])
    if len(argv) > 5:
        nbPartie = int(argv[5])
    if len(argv) > 6:
        nbRep = int(argv[6])
    if len(argv) > 7:
        matrice = int(argv[7])
    if len(argv) > 8:
        pourcentTetu = float(argv[8])
    if len(argv) > 9:
        seed = int(argv[9])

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
            matriceChosen = matricePoint # matrice par défaut

    match regleId:
        case 0:
            regle = "PlusForteRécompenseCumulée"
            print("Règle choisie : PlusForteRécompenseCumulée")
        case 1:
            regle = "MajoritéSimple"
            print("Règle choisie : MajoritéSimple")
        case 2:
            regle = "PoissonRouge"
            print("Règle choisie : PoissonRouge")
        case 3:
            regle = "ChangeRandomSiEchec"
            print("Règle choisie : ChangeRandomSiEchec")
        case _:
            print("Règle introuvable")
            regle = "PlusForteRécompenseCumulée" # regle par défaut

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

    # testGagnantNJeux(10, nbJoueurs, nbTourMax, matriceChosen, rng, regle, log)

    chercherMinMax(nbRep, nbPartie, nbJoueurs, nbTourMax, matriceChosen, rng, regle, pourcentTetu, log)

if __name__ == "__main__":
  main(sys.argv)