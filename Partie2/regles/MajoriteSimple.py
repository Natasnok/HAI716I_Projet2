class MajoriteSimple:
    def __init__(self, rng, pourcentTetu):
        self.name = "MajoriteSimple"
        self.rng = rng
        self.tetu = bool(rng.random() < pourcentTetu) 

        self.vuRouge = 0
        self.vuBleu = 0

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
            couleurPartenaire = color

            if couleurPartenaire == 0:
                self.vuRouge += 1
            else:
                self.vuBleu += 1