# Faça um algoritmo que leia o nome e a idade de um conjunto de nadadores a partir da idade classifica-o em uma das seguintes categorias: 
# infantil A = 5 - 7 anos
# infantil B = 8-10 anos
# juvenil A = 11-13 anos
# juvenil B = 14-17 anos
# adulto = maiores de 18 anos
# O programa deve terminar quando o nome for = “FIM”
# Após a leitura dos dados motre a quantidade de alunos em cada categoria e o percentual da categoria.
# Mostre também o total de alunos de todas as categorias.


# USEI A INTERNET PARA ENCONTRAR UM FORMA CURTA DE FAZER A PORCENTAGEM


infantilA=[]
infantilB=[]
juvevilA=[]
juvenilB=[]
adulto=[]

while True:
    nome= input("Digite o nome do nadador(a) (Digite 'FIM' para encerrar): ")
    
    if nome.upper().strip() == 'FIM':       
        break
    
    try:
        idade= int(input(f"Digite a idade do(a) {nome}: "))
        
        if 5 <= idade <=7: 
            infantilA.append([nome, idade])
        
        elif 8 <= idade <=10: 
            infantilB.append([nome, idade])

        elif 11 <= idade <=13: 
            juvevilA.append([nome, idade])
            
        elif 14 <= idade <=17: 
            juvenilB.append([nome, idade])
        
        elif idade >= 18:           
            adulto.append([nome, idade])
        
        else:
            print("Idade deve ser maior que 5 anos, nadador não cadastrado")
                       
    except:
        print("Digite um número valido")

nadadortot = len(infantilA) + len(infantilB) + len(juvevilA) + len(juvenilB) + len(adulto)

percentinfA = (len(infantilA) / nadadortot) * 100
percentinfB = (len(infantilB) / nadadortot) * 100
percentjuvA = (len(juvevilA) / nadadortot) * 100
percentjuvB = (len(juvenilB) / nadadortot) * 100
percentadult = (len(adulto) / nadadortot) * 100

print()
print(f"Há {nadadortot} nadadores cadastrados no total")
print()

print(f"Há {len(infantilA)} cadastrados na categoria infantil A um percentual de {percentinfA}% do total de alunos")
for x in infantilA:
    print(f"Aluno(a): {x[0]} | idade: {x[1]}")
print()

print(f"Há {len(infantilB)} cadastrados na categoria infantil B um percentual de {percentinfB}% do total de alunos")
for c in infantilB:
    print(f"Aluno(a): {c[0]} | idade: {c[1]}")
print()

print(f"Há {len(juvevilA)} cadastrados na categoria juvenil A um percentual de {percentjuvA}% do total de alunos")
for v in juvevilA:
    print(f"Aluno(a): {v[0]} | idade: {v[1]}")
print()

print(f"Há {len(juvenilB)} cadastrados na categoria juvenil B um percentual de {percentjuvB}% do total de alunos")
for b in juvenilB:
    print(f"Aluno(a): {b[0]} | idade: {b[1]}")
print()

print(f"Há {len(adulto)} cadastrados na categoria adulto um percentual de {percentadult}% do total de alunos")
for n in adulto:
    print(f"Aluno(a): {n[0]} | idade: {n[1]}")






       

    
    