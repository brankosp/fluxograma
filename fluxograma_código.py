continuar = "s"  # variável que controla o loop

while continuar.lower() == "s":  # começo do loop 
    palavras = []  # lista para armazenar as 10 palavras
    
    print("\n" + "="*30)
    print("Digite 10 palavras:")
    print("="*30)
    
    for i in range(10):  # loop para receber 10 palavras
        palavra = input(f"Palavra {i+1}: ").strip()
        palavras.append(palavra)
    
    print("\nAs 10 palavras digitadas foram:")
    print(", ".join(palavras))  # informa as palavras que foram digitadas

    # Analisar vogais para cada palavra
    for palavra in palavras:
        vogais = []  # guarda as vogais 
        consoantes = []  # guarda as consoantes 

        for letra in palavra:
            if letra.lower() in "aeiou":  # passa por letra por letra 
                vogais.append(letra)  # se for uma das letras informadas guarda em vogais 
            else:
                consoantes.append(letra)  # se não for guarda 

        numeros_vogais = len(vogais)  # conta quantas letras foram guardadas 

        print("\n" + "="*30)
        print(f"Palavra: {palavra}")
        print(f"Vogais encontradas: {', '.join(vogais) if vogais else 'Nenhuma'}")  # informa as vogais que foram achadas 
        print(f"Total de vogais: {numeros_vogais}")  # informa a quantidade de vogais
        print("="*30)

    continuar = input("\nQuer digitar outras 10 palavras? (s/n): ").strip().lower()  # loop para digitar mais palavras 

print("\nPrograma encerrado. Até mais!")




'''Inicialização Incorreta do Contador: O contador é definido como "contador + 1" antes de ser inicializado com "0".

Ordem Invertida: A operação "Contador = contador + 1" aparece antes da inicialização "Contador = 0".

Condição sem Contexto: Existem dois blocos "Não" consecutivos sem perguntas/condições associadas.

Incremento Inadequado: O contador é incrementado para "10" diretamente, sem lógica aparente.

String de Vogais não Utilizada: A "string vazia para vogais" é criada, mas não há operações subsequentes usando essa string.

Fluxo de Decisão Incoerente: A condição "Letra é vogal?" tem duas saídas "SIM", quando deveria ter "SIM" e "NÃO".

Looping Inadequado: A estrutura de repetição para processar palavras e letras está fragmentada e desconexa.

Exibição Fora de Contexto: O bloco "Mostra na tela: Palavra: X Vogal: Y" aparece sem definir os valores de X e Y.

Setas e Conexões Ausentes: Faltam setas conectando vários blocos, tornando o fluxo ilegível.

Blocos Soltos: Vários blocos (como "Próxima palavra" e "Próxima letra") estão isolados sem conexões claras.

Condição de Término Ambígua: A condição "Todas as palavras Processadas?" não está claramente vinculada a um loop.

Elementos Gráficos Inconsistentes: Uso incorreto de formatos de blocos para diferentes operações (processamento, decisão, etc.).'''