import sys
import random

from GestionnaireDeJeu import *
from GestionnaireDePartie import *

from strategies.a import *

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

    if len(argv) > 1:
        log = argv[1] == "True"
    if len(argv) > 2:
        matrice = int(argv[2])
    if len(argv) > 3:
        nbTourMax = int(argv[3])
    if len(argv) > 4:
        nbJoueurs = int(argv[4])
    if len(argv) > 5:
        seed = int(argv[5])

    if seed == None:
        seed = random.randint(100000, 999999)
    print(f"Seed de la partie : {seed}")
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

    joueurs = []
    for i in range(nbJoueurs):
        joueurs.append(A(rng))
    
    jeu = GestionnaireDeJeu(joueurs, nbTourMax, rng, matriceChosen, log) 
    jeu.start()
if __name__ == "__main__":
  main(sys.argv)