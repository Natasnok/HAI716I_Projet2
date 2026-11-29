class PlusForteRécompenseCumulée:
    def __init__(self, rng, pourcentTetu):
        self.name = "PlusForteRécompenseCumulée"
        self.rng = rng
        self.tetu = bool(rng.random() < pourcentTetu) 

        self.totPointRouge = 0
        self.totPointBleu = 0

        self.color = rng.randint(0,1) # fais un pile ou face (0 = rouge, 1 = bleu)
    
    def nextColor(self):
        if self.totPointRouge > self.totPointBleu: # +victoire rouge -> rouge
            self.color = 0   
        if self.totPointBleu > self.totPointRouge: # +victoire bleu -> bleu
            self.color = 1

        return self.color # égalité : on garde sa couleur

    def updateMemory(self, color, score):
        if self.tetu: # si le joueur est têtu, il ne change jamais de couleur
            return

        point = score if score > 0 else -1
        if color == 0: # rouge
            self.totPointRouge += point
        else: # bleu
            self.totPointBleu += point