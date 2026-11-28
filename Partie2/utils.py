import random

from GestionnaireDeJeu import *
from GestionnaireDePartie import *

from strategies.PlusForteRécompenseCumulée import *
from strategies.MajoritéSimple import *

def creerJoueurs(nbJoueurs, rng, regle):
    joueurs = []
    for i in range(nbJoueurs):
        match regle:
            case "PlusForteRécompenseCumulée":
                joueurs.append(PlusForteRécompenseCumulée(rng))
            case "MajoritéSimple":
                joueurs.append(MajoriteSimple(rng))
            case _:
                print("Règle inconnue :", regle)
    
    print("Nombre de joueurs :", nbJoueurs)
    return joueurs

def testGagnantNJeux(n, nbJoueurs, nbTourMax, matriceChosen, rng, regle):
    nbVictoireBleu = 0
    nbVictoireRouge = 0
    nbConverge = 0

    for i in range(n):
        seedPartie = rng.randint(100000, 999999)
        rngPartie = random.Random(seedPartie)
        print("Seed de la partie n", i+1, "du test :", seedPartie)
        joueurs = creerJoueurs(nbJoueurs, rngPartie, regle)
        jeu = GestionnaireDeJeu(joueurs, nbTourMax, rngPartie, matriceChosen, False) 
        res, nbTour = jeu.start()

        if res == "Bleu":
            nbVictoireBleu += 1
        elif res == "Rouge":
            nbVictoireRouge += 1
        else:
            nbConverge += 1

        print("Partie terminée après", nbTour, "tours")
        if res == "Converge":
            print("La partie n'a pas convergé vers un gagnant")
        else: 
            print("La partie a convergé vers le gagnant :", res)
        
    
    print("\n========== RÉSULTATS DES TESTS ==========")
    print("Résultats après", n, "parties :")
    print("Victoires Bleu :", nbVictoireBleu)
    print("Victoires Rouge :", nbVictoireRouge)
    print("Pas de convergences :", nbConverge)