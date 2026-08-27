negativos = 0
pares = 0
intervalo = 0


print("Digite os números, para finalizar digite 'fim'")

while True:
    numeros_digitados = input("Digite um número: ").strip().lower()

    if numeros_digitados == 'fim':
        break
    
    try:
        numeros = float(numeros_digitados)
        
        if numeros < 0:
            negativos += 1
            
        if numeros % 2 == 0:
            pares += 1
            
        if (10 <= numeros <= 30) or (50 <= numeros <= 70):
            intervalo += 1
            
    except:
        print("Os caracteres que foram digitados não são números, tente novamente.")

print(f"Quantidade de números negativos: {negativos}")
print(f"Quantidade de números pares: {pares}")
print(f"Quantidade de números entre [10 e 30] ou [50 e 70]: {intervalo}")