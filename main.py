class Aluno:

    def __init__(
        self,
        nome,
        idade,
        faixa,
        anos_na_faixa,
        frequencia,
        competicoes,
        graus=0
    ):
        self.nome = nome
        self.idade = idade
        self.faixa = faixa.lower()
        self.anos_na_faixa = anos_na_faixa
        self.frequencia = frequencia
        self.competicoes = competicoes
        self.graus = graus

    def calcular_indice_desempenho(self):

        indice = (
            self.frequencia * 0.5 +
            self.competicoes * 5 +
            self.graus * 2
        )

        return indice

    def verificar_promocao(self):

        regras = {
            "branca": {
                "proxima": "azul",
                "idade": 16,
                "tempo": 2
            },
            "azul": {
                "proxima": "roxa",
                "idade": 16,
                "tempo": 1.5
            },
            "roxa": {
                "proxima": "marrom",
                "idade": 18,
                "tempo": 1
            },
            "marrom": {
                "proxima": "preta",
                "idade": 19,
                "tempo": 1
            }
        }

        if self.faixa == "preta":
            return "Faixa máxima atingida."

        regra = regras[self.faixa]

        idade_ok = self.idade >= regra["idade"]
        tempo_ok = self.anos_na_faixa >= regra["tempo"]

        if idade_ok and tempo_ok:
            return f"Apto para avaliação da faixa {regra['proxima']}."

        return "Ainda não atende aos requisitos mínimos."


aluno1 = Aluno(
    nome="João Silva",
    idade=17,
    faixa="branca",
    anos_na_faixa=2.3,
    frequencia=85,
    competicoes=3,
    graus=4
)

print(aluno1.calcular_indice_desempenho())
print(aluno1.verificar_promocao())
