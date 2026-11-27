COLOR = {0:"Rouge",1:"Bleu"}

class GestionnaireDePartie:
    def __init__(self, player1, player2, matriceScore, log):
        self.p1 = player1
        self.p2 = player2

        self.matriceScore = matriceScore
        self.log = log

    def manche(self):
        color1= self.p1.nextColor()
        color2= self.p2.nextColor()

        score = self.matriceScore[color1][color2]

        if self.log:
            print("Score =", score, "(",COLOR[color1],",",COLOR[color2],")")

        self.p1.updateMemory(color1, score)
        self.p2.updateMemory(color2, score)

        return color1, color2, score