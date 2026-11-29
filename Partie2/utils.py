import random

from GestionnaireDeJeu import *
from GestionnaireDePartie import *

from regles.ChangeRandomSiEchec import ChangeRandomSiEchec
from regles.PlusForteRécompenseCumulée import *
from regles.MajoriteSimple import *
from regles.PoissonRouge import *

def creerJoueurs(nbJoueurs, rng, regle, log, pourcentTetu=0.05):
    joueurs = []
    for i in range(nbJoueurs):
        match regle:
            case "PlusForteRécompenseCumulée":
                joueurs.append(PlusForteRécompenseCumulée(rng, pourcentTetu))
            case "MajoritéSimple":
                joueurs.append(MajoriteSimple(rng, pourcentTetu))
            case "PoissonRouge":
                joueurs.append(PoissonRouge(rng, 5, pourcentTetu)) # oublie tous les 5 tours
            case "ChangeRandomSiEchec":
                joueurs.append(ChangeRandomSiEchec(rng, 0.5, pourcentTetu)) # pile ou face si perd -> change de couleur
            case _:
                print("Règle inconnue :", regle)

    if log:
        print("Nombre de joueurs :", nbJoueurs)
    return joueurs

def testGagnantNJeux(n, nbJoueurs, nbTourMax, matriceChosen, rng, regle, pourcentTetu, log):
    nbVictoireBleu = 0
    nbVictoireRouge = 0
    nbConverge = 0

    data = []

    for i in range(n):
        seedPartie = rng.randint(100000, 999999)
        rngPartie = random.Random(seedPartie)
        if log:
            print("\n")
            print("Seed de la partie n", i+1, "du test :", seedPartie)
        joueurs = creerJoueurs(nbJoueurs, rngPartie, regle, log, pourcentTetu)
        jeu = GestionnaireDeJeu(joueurs, nbTourMax, rngPartie, matriceChosen, log)
        res, nbTour = jeu.start()

        if res == "Bleu":
            nbVictoireBleu += 1
        elif res == "Rouge":
            nbVictoireRouge += 1
        else:
            nbConverge += 1

        data.append((res, nbTour, seedPartie))

        if log:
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

    return data

def chercherMinMax(nbRep, n, nbJoueurs, nbTourMax, matriceChosen, rng, regle, pourcentTetu, log):
    converges = []
    nbEchecs = 0

    for i in range(nbRep):
        resultats = testGagnantNJeux(n, nbJoueurs, nbTourMax, matriceChosen, rng, regle, pourcentTetu, log)
        for res, nbTour, seedPartie in resultats:
            if res in ("Bleu", "Rouge"):
                converges.append((nbTour, seedPartie))
            else:
                nbEchecs += 1

    print("\n========== MIN / MAX FINDER ==========")
    print("Parties jouées :", nbRep * n, "| non convergées en", nbTourMax, "tours :", nbEchecs)

    if not converges:
        print("Aucune partie n'a convergé : augmente nbTourMax")
        return None

    (tourMin, seedMin), (tourMax, seedMax) = min(converges), max(converges)
    print("Min de tours quand ça converge :", tourMin, "(seed", seedMin, ")")

    if nbEchecs == 0:
        print("Max de tours pour que tous convergent :", tourMax, "(seed", seedMax, ")")
    else:
        print("Max parmi les parties convergées :", tourMax, "(seed", seedMax, ")")
        print("Attention : certaines parties n'ont pas convergé, le vrai max est > nbTourMax")

    return (tourMin, seedMin), (tourMax, seedMax), nbEchecs