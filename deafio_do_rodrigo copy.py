
continuar = "s"  # variável que controla o loop

while continuar.lower() == "s": #começo do loop 
    palavra = input("Digite uma palavra: ").strip() #recebe a palavra 
    print(f"A palavra digitada foi {palavra}") #informa a palavra que foi digitada 

    vogais = [] #quarda as vogais 
    consoantes = [] # quarda as consoantes 

    for letra in palavra:
        if letra.lower() in "aeiou": # passa por letra por letra 
            vogais.append(letra) # se for uma das letras informadas quarda em vogais 
        else:
            consoantes.append(letra) #se não for quarda 

    numeros_vogais = len(vogais) # contas quantas letras foram quardadas 

    print(f"As vogais encontradas foram: {vogais}") #informa as vogais que foram achadas 
    
    print(f"Dentro da palavra '{palavra}' temos {numeros_vogais} vogais.\n") #informa a palavra digitada e as vogais encontradas 

    continuar = input("Quer digitar outra palavra? (s/n): ").strip().lower() #loop para digitar mais palavras 

print("Programa encerrado. Até mais!")
 
#problemas encontrados 
# 1.  contador que faz um loop 10 vezes 