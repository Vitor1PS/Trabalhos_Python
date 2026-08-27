
aprovados=0
reprovados=0
    
for i in range(8):
    nomes = input("Digite o nome do aluno:")

    while True:
        notas = input("Digite a quantidade de acertos do aluno:")

        try:
            notas = int(notas)

            if 0 <= notas <= 10:
                break
            
            else:
                print("Nota não é um número entre 0 e 10)")

        except:
            print("Caractere digitado não é um número inteiro.")   

    if notas >= 7:
        aprovados = aprovados + 1
    else:
        reprovados = reprovados + 1

print(f"Quantidade de alunos aprovados com nota superior a 70% da prova: {aprovados}")
print(f"Quantidade de alunos reprovados com nota inferior a 70% da prova: {reprovados}")



