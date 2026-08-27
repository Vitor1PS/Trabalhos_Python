# num = [2,5,9,1]
# num[2] = 3
# num.append(7)
# num.sort(reverse=True)
# num.insert(2, 0)
# if 4 in num:    
#     num.remove(4)
# else:
#     print("não achei o numero 5")
# print(num)
# print(f'Essa lista tem {len(num)} elementos')


# valores = []
# valores.append(5)
# valores.append(9)
# valores.append(4)

# for c, v in enumerate(valores):
#     print(f"na posicao {c} encontrei o valor {v}!")
# print('Cheguei ao final da lista')    



# listaum= []
# maior = 0
# menor = 0
# for c in range (5):
#     listaum.append(int(input(f"Digite o valor para a posicao {c}: ")))
#     if c == 0:
#         maior = menor = listaum[c]
#     else:
#         if listaum[c] > maior:
#             maior = listaum[c]
#         if listaum[c] < menor:
#             menor = listaum[c]    

# print (f"Voce digitou os valores: {listaum}")
# print (f"O maior numero foi {maior} nas posicoes ")
# for i, v in enumerate(listaum):
#     if v == maior:
#         print(f"{i}", end="")
# print("")
# print (f"O menor numero foi {menor} nas posicoes ")
# for i, v in enumerate(listaum):
#     if v == menor:
#         print(f"{i}", end="")


# lista = []

# while True:
#     entrada = input("Digite um numero, para parar digite 'sair': ")
#     if entrada.lower() == "sair":
#         break

#     try:
#         numero = float(entrada)

#         if numero not in lista:
#             lista.append(numero)
#         else:
#             print("numero nao adicionado valor duplicado")

#     except ValueError:
#         print("Digite um numero valido ou sair")

# lista.sort()
# print(f"lista em ordem crescente: {lista}")
            
# lista = []

# for i in range(1,6):
#     while True: 
#         try:    
#             numero = int(input(f"Digite o {i} numero: "))
        
#             if len(lista) == 0 or numero > lista[-1]:
#                 lista.append(numero)
            

#             else:
#                 pos = 0
#                 while pos < len(lista):
#                     if numero <= lista[pos]:
#                         lista.insert(pos, numero)
#                         break
#                     pos +=1
#             break
#         except ValueError:
#             print("numero invalido ")

# print("",[lista])

# lista = []
# dado = []
# mai = men = 0
# while True:
#     nome = input("Digite o nome: (ou 'sair' para parar): ")
        
#     if nome.strip().lower() == 'sair':
#         break
        
#     while True:
#         try:       
#             peso = int(input("Digite o peso: "))                        
#             break
                
#         except ValueError:
#             print("Peso nao e valido") 
       
    
#     if peso == 0:
#         mai = men = peso
        
#     else:
#         if peso > mai:
#             mai = peso
            
#         if peso < men:
#             men = peso
        
# lista.append([nome, peso])       



# print(f"A lista tem {len(lista)} de pessoas cadastradas")
# print(f"O maior peso é de {mai} kg")
# print(f"O menor peso é de {men} kg")

# num = [[], []]

# for c in range (1, 8):
#     valor = int(input(f"Digite o {c} valor: "))
#     if valor % 2 == 0:
#         num[0].append(valor)
#     else:
#         num[1].append(valor)
# print(f"os valores pares digitados: {num[0]}")        
# print(f"os valores impares digitados: {num[1]}")   


# matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]] 

# for l in range(0, 3):
#     for c in range(0, 3):
#         matriz [l] [c] = int(input(f"Digite um valor para a posicao {l}, {c}:"))
# for l in range (0, 3):
#     for c in range (0, 3):
#         print(f"[{matriz [l] [c]}]", end="")   
#     print()    


# ficha = []
# while True:
#     nome = str(input("nome: "))
#     nota1 = float(input("nota 1: "))
#     nota2 = float(input("nota 2: "))
#     media = (nota1 + nota2) / 2
#     ficha.append([nome, [nota1, nota2], media])
#     resp = str(input("Deseja continuar?"))
#     if resp in "Nn":
#         break
    
# ficha.sort(key=lambda x: x[2], reverse=True)
# for i, a in enumerate(ficha):    
#     print(f"{i:<4}{a[0]:<10}{a[2]:>8.1f}")
    
# while True:
#     opc = int(input("Mostrar a nota de qual aluno? (999 interrompe): "))
#     if opc == "999":
#         print("Finalizando")
#     break

# if opc <= len(ficha) -1:
#     print(f"Notas de {ficha[opc] [0]} sao {ficha [opc] [1]}")


# matriz = [[0,0,0], [0,0,0], [0,0,0]]
# for l in range(0,3):
#     for c in range (0,3):
#         matriz[l][c] = int(input("Digite um valor: "))
        
# print (matriz)  

# from random import randint
# from time import sleep

# lista = []
# jogos = []
# cont = 0
# qtd = int(input("Digite o numero de sorteios: "))
# total = 1
# while total <= qtd:
#     cont = 0
#     while True:
#         num = randint(1,60)
#         if num not in lista:
#             lista.append(num)
#             cont +=1
#         if cont >= 6:
#             break
#     lista.sort()
#     jogos.append(lista[:])
#     lista.clear()
#     total += 1
# for i, l in enumerate (jogos):
#     print(f"Jogos {i +1}: {l}")
#     sleep(1)
    
                                                                                      
# lista = []

# while True: 
#     nome = input("Digite o nome do aluno: (para parar digite 'sair'): ")
#     if nome.strip().lower() == 'sair':
#         break
    
#     notasalunos = []
#     somanota = 0
#     for j in range(2):
#         while True:
#             try:
#                 nota = float(input(f"Digite a nota numero {j+1}: "))       
#                 if 0 <= nota <= 10:
#                     somanota += nota
#                     notasalunos.append(nota)
#                     break
#                 else:
#                     print("Nota invalida digite um número entre 0 e 10")
#             except:
#                 print("Nota invalida")
        
#     media = somanota /2
    
#     lista.append([nome, somanota, media, notasalunos])

# lista.sort(key=lambda x: x[2])

# for i, n in enumerate(lista):
#     print(f"{i +1}. Nome: {n[0]} | Notas somadas: {n[1]} | Média: {n[2]} ")
    
# while True:    
#     opcstr = input("Digite o numero do aluno que deseja ver as notas: (digite 'sair' para cancelar): ")
#     if opcstr.strip().lower() == 'sair':        
#         break
    
#     try:
#         opc = int(opcstr)
#         indice = opc - 1
        
#         if 0 <= indice < len(lista):
#             aluno = lista[indice]
#             print(f"As notas de {aluno[0]} são {aluno[3][0]} e {aluno[3][1]}\n") 
#         else:
#             print("Número de aluno não encontrado. Tente novamente.\n")
            
#     except ValueError:
#         print("Opção inválida. Digite apenas o número do aluno ou 'sair'.\n")

professor = []
for i in range(10):   
    nome = input("Digite o nome do professor (Digite 'sair' para cancelar): ")
    if nome.lower().strip() == 'sair':
        break
        
    somanota = 0
    for j in range(8):
        try:
            nota = int(input("Digite as notas entre 0 e 5 para o professor: "))
            if 0 < nota <5:
                somanota += nota
            else:
                print("Nota deve ser entre 0 e 5")
        except ValueError:
            print("Numero invalido.")
            
    media = somanota / 8            
    professor.append([nome, somanota, media])
    
professor.sort(key=lambda x:x [2])
    
for n in professor:
    print(f"Professor {n[0]} | Nota:{n[1]} | Media:{n[2]}")

                
            
            
    
        