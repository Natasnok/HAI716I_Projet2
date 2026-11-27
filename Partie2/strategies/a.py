class A:
    def __init__(self, rng):
        self.name = ""
        self.rng = rng

        self.totPointRouge = 0
        self.totPointBleu = 0

        self.color = None

        random = rng.randint(0,1) # fais un pile ou face
        if random == 0: # 0 = rouge
            self.color = 0
        else: # 1 = bleu
            self.color = 1
    
    def nextColor(self):
        if self.totPointRouge > self.totPointBleu:
            self.color = 0   
        if self.totPointBleu > self.totPointRouge:
            self.color = 1

        return self.color


    def updateMemory(self, color, score):
        if score == 0:
            if color == 0: 
                self.totPointRouge -= 12
            else: 
                self.totPointBleu -= 12
        else:
            if color == 0: 
                self.totPointRouge += 10
            else: 
                self.totPointBleu += 10

        print(self.totPointRouge, self.totPointBleu, score)