# Escrever um algoritmo que leia, para um número não determinado de alunos, as 3 notas obtidas por cada aluno.
# Calcular a média de aproveitamento, usando a fórmula:
# MA = ( Nota1 + Nota2 x 2 + Nota3 x 3 ) / 6

# A atribuição de conceitos obedece a tabela abaixo:
# Média de Aproveitamento - Conceito
# 9,0 e <= 10,0                         - A
# 7,5 e < 9,0                             - B
# 6,0 e < 7,5                             - C
# 4,0 e < 6,0                             - D
# < 4,0                                      - E
# O algoritmo deve escrever o número do aluno, suas notas, a média de aproveitamento, o conceito correspondente e a mensagem: APROVADO se o conceito for A,B ou C e REPROVADO se o conceito for D ou E.



def conceito(ma):
    if ma >= 9.0 and ma <= 10.0:
        return "A"
    elif ma >= 7.5 and ma < 9.0:
        return "B"
    elif ma >= 6.0 and ma < 7.5:
        return "C"
    elif ma >= 4.0 and ma < 6.0:
        return "D"
    else:
        return "E"

def conceito_mensagem(conceito):
    if conceito in ["A", "B", "C"]:
        return "APROVADO"
    else:
        return "REPROVADO"

def calculo_ma(notas):
    return (notas[0] + notas[1] * 2 + notas[2] * 3) / 6

def verificar_margem_nota(nota):
        if nota < 0 or nota > 10:
            print("Nota invalida, digite um numero entre 0 e 10.")
            return True
        else:
            return False
        
def adicionar_ma(notas):
    ma = calculo_ma(notas)
    lista.append((nome, notas, ma))

lista = []

while True:
    nome = input("Digite o nome do aluno: ")
    notas = []
    
    if nome == "0":
        break
    
    for x in range(3):
        while True:    
            try:
                nota = float(input(f"Digite a {x+1}ª nota: "))
                if not verificar_margem_nota(nota):
                    notas.append(nota)
                    break
            except:
                print("Entrada invalida, digite um número.")
                
    adicionar_ma(notas)        
    
for aluno in lista:
    conceito_aluno = conceito(aluno[2])
    mensagem = conceito_mensagem(conceito_aluno)
    print(f"Aluno: {aluno[0]}, Notas: {aluno[1]}, Média de Aproveitamento: {aluno[2]:.2f}, Conceito: {conceito_aluno}, Resultado Final: {mensagem}")
    




