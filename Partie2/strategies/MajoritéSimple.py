class MajoriteSimple:
    def __init__(self, rng):
        self.name = "MajoriteSimple"
        self.rng = rng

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
        if score > 0:
            partenaire = color
        else:
            partenaire = 1 - color

        if partenaire == 0:
            self.vuRouge += 1
        else:
            self.vuBleu += 1