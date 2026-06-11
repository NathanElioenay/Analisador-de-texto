from time import sleep
frase = input('Digite uma frase: ').strip()

while True:
    print('===== ANALISADOR DE TEXTO =====')
    print('''1. Quantidade total de caracteres
2. Quantidade de caracteres sem espaços
3. Texto em maiúsculas
4. Texto em minúsculas
5. Texto em formato de título
6. Quantidade de palavras
7. Maior palavra da frase
8. Verificar se uma palavra existe na frase
9. Verificar se a frase é um palíndromo
10. Mostrar a frase invertida
0. Encerrar
''')
    opcao = None
    while opcao not in [1,2,3,4,5,6,7,8,9,10,0]:
        try:
            opcao = int(input('Escolha uma opção: '))
            print('---------------------------------')
        except ValueError:
            print('Digite apenas numeros.')
    if opcao == 1:
        print(f'Quantidade total de {len(frase)} caracteres.')
        print('---------------------------------')
    elif opcao == 2:
        sem_espaco = frase.replace(" ","")
        print(f'Quantidade de {len(sem_espaco)} caracteres sem espaço.')
        print('---------------------------------')
    elif opcao == 3:
        print('Texto em maiúsculas: \n'
              f'{frase.upper()}')
        print('---------------------------------')
    elif opcao == 4:
        print('texto em minúsculas: \n'
              f'{frase.lower()}')
        print('---------------------------------')
    elif opcao == 5:
        print('Texto em formato de título: \n'
              f'{frase.title()}')
        print('---------------------------------')
    elif opcao == 6:
        palavras = frase.split()
        print(f'Quantidade de {len(palavras)} palavras no texto.')
        print('---------------------------------')
    elif opcao == 7:
        palavra = frase.split()
        if palavra:
            print(f'A maior palavra da frase é "{max(palavra, key=len)}"')
            print('---------------------------------')
        else:
            print('Nenhuma palavra encontrada...')
    elif opcao == 8:
        palavra = input('Digite a palavra que deseja procurar: ').strip()
        if palavra.lower() in frase.lower().split():
            print(f'A palavra "{palavra}" existe na frase.')
            print('---------------------------------')
        else:
            print(f'A "{palavra}" não existe na frase')
            print('---------------------------------')
    elif opcao == 9:
        palindromo = frase.lower().replace(" ", "")
        if palindromo == palindromo[::-1]:
            print(f'A frase"{palindromo}" \né um PALÍNDROMO')
            print('---------------------------------')
        else:
            print(f'A frase "{palindromo}" \nNÃO é um palíndromo.')
            print('---------------------------------')
    elif opcao == 10:
        invertida = frase[::-1]
        print('Frase invertida: \n' \
              f'{invertida}')
        print('---------------------------------')
    elif opcao == 0:
        print('Finalizando o programa...')
        print('---------------------------------')
        sleep(1)
        break
    else:
        print('Opção inválida...')
print('Volte sempre!!!')
            
     