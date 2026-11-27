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

            if self.log:
                print("Nombre de bleus :", self.nbBleu)


    def start(self):
        nbJoueurs = len(self.joueurs)
        nbTours = self.nbtoursMax
        while nbTours !=0:
            nbTours -=1
            self.nbBleu = 0

            self.tour()

            if self.nbBleu == 0 or self.nbBleu == nbJoueurs:
                result = "Rouge l'emporte"
                if self.nbBleu == nbJoueurs:
                    result = "Bleu l'emporte"

                nbTourRequis = self.nbtoursMax - nbTours
                print(result, "en", nbTourRequis)
                return 1
        
        if self.log:
            print("n'a pas fini en", self.nbtoursMax)
            if nbJoueurs-self.nbBleu>self.nbBleu:
                print("Rouge l'emporte par forfait")
            else: 
                print("Bleu l'emporte par forfait")
            

