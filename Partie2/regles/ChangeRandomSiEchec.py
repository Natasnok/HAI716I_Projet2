class ChangeRandomSiEchec:
    def __init__(self, rng, p, pourcentTetu):
        self.name = "ChangeRandomSiEchec"
        self.rng = rng
        self.tetu = bool(rng.random() < pourcentTetu) 

        self.p = p
        self.color = rng.randint(0, 1) # fais un pile ou face (0 = rouge, 1 = bleu)

    def nextColor(self):
        return self.color

    def updateMemory(self, color, score):
        if self.tetu: # si le joueur est têtu, il ne change jamais de couleur
            return
        if score == 0 and self.rng.random() < self.p: # si échec, change de couleur avec probabilité p
            self.color = 1 - color