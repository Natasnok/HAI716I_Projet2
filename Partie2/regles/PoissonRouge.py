class PoissonRouge:
    def __init__(self, rng, tMaxOubli, pourcentTetu):
        self.name = "PoissonRouge"
        self.rng = rng
        self.tMaxOubli = tMaxOubli # tous les t tours, la mémoire est effacée
        self.tetu = bool(rng.random() < pourcentTetu) 

        self.vuRouge = 0
        self.vuBleu = 0
        self.tour = 0 # compteur de tours -> si tour == tMaxOubli, il oublie tout

        self.color = rng.randint(0,1) # fais un pile ou face (0 = rouge, 1 = bleu)
            
    def nextColor(self):
        if self.vuRouge > self.vuBleu: # rouge +vu -> rouge
            self.color = 0
        if self.vuBleu > self.vuRouge: # bleu +vu -> bleu
            self.color = 1

        return self.color # égalité : on garde sa couleur

    def updateMemory(self, color, score):
        if self.tetu: # si le joueur est têtu, il ne change jamais de couleur
            return

        if score > 0:
            partenaire = color
        else:
            partenaire = 1 - color

        if partenaire == 0:
            self.vuRouge += 1
        else:
            self.vuBleu += 1

        self.tour += 1

        if self.tour == self.tMaxOubli: # oublie
            self.vuRouge = 0
            self.vuBleu = 0
            self.tour = 0