palavra = str(input('Digitre uma palavra'))

if any(char.isdigit() for char in palavra): 
    print("erro")
