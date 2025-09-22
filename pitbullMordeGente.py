# def cria funções (ou metodos dentro da classe)
class Animal:
    nome = ""
    especie = ""
    raça = ""
    cor = ""

c1 = Animal()
c1.nome = "Leandro"
c1.especie = "humano"
c1.raça = "Homo sapiens"
c1.cor = "branco"

    def acorda(self):
        print("Ai-Chavinho")
    def dormir(self):
        print("AN-AN-AN-AN")
        #
        #
        #
        #

print("Animal: ", c1.nome, "-", c1.especie, "-", c1.raça, "cor", c1.cor)
c1.acorda()
c1.dormir()