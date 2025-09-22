class Jogo:
    nome = ""
    genero = ""
    jogadores = 0

    def iniciar(self):
        print("iniciando:", self.nome)
    def jogar(self):
        print("jogando:", self.nome, "com", self.jogadores, "jogadores")

j1 = Jogo()
j1.nome = "Minecraft"
j1.genero = "Sandbox"
j1.jogadores = 30

print("Jogo: ", j1.nome, "-", j1.genero)
j1.iniciar()
j1.jogar()

j2 = Jogo()
j2.nome = "Dark Souls"
j2.genero = "soulslike"
j2.jogadores = 15

print("Jogo: ", j2.nome, "-", j2.genero)
j2.iniciar()
j2.jogar()

j3 = Jogo()
j3.nome = "SpongeBob SquarePants: Battle for Bikini Bottom Rehydrated"
j3.genero = "aventura"
j3.jogadores = 200

print("Jogo: ", j3.nome, "-", j3.genero)
j3.iniciar()
j3.jogar()

j4 = Jogo()
j4.nome = "Fuck Putin"
j4.genero = "Simulador"
j4.jogadores = 7500

print("Jogo: ", j4.nome, "-", j2.genero)
j4.iniciar()
j4.jogar()