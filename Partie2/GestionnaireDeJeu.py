import copy

from GestionnaireDePartie import GestionnaireDePartie

class GestionnaireDeJeu:
    def __init__(self, joueurs, nbtoursMax, rng, matrice, log):
        self.joueurs = joueurs
        self.nbtoursMax = nbtoursMax
        self.rng = rng
        self.matrice = matrice
        self.log = log

        self.nbBleu = 0

    def tour(self):
        copyJoueurs = self.joueurs.copy()

        while len(copyJoueurs) > 1:
            i1 = self.rng.randrange(len(copyJoueurs))
            p1 = copyJoueurs.pop(i1)

            i2 = self.rng.randrange(len(copyJoueurs))
            p2 = copyJoueurs.pop(i2)

            partie = GestionnaireDePartie(
                p1, p2, self.matrice, self.log
            )

            colorP1, colorP2, score = partie.manche()

            self.nbBleu += colorP1 + colorP2

    def start(self):
        nbJoueurs = len(self.joueurs)
        nbTours = self.nbtoursMax

        for numTour in range(1, self.nbtoursMax + 1):
            nbTours -=1
            self.nbBleu = 0

            self.tour()

            if self.log:
                print("Tour", numTour, ":", self.nbBleu, "Bleu |", nbJoueurs - self.nbBleu, "Rouge")

            if self.nbBleu == 0 or self.nbBleu == nbJoueurs:
                gagnant = "Rouge"
                if self.nbBleu == nbJoueurs:
                    gagnant = "Bleu"

                nbTourRequis = self.nbtoursMax - nbTours
                
                return gagnant, nbTourRequis
        return "Converge", self.nbtoursMax
            

