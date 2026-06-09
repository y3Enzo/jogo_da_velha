def verificar_linhas(tabuleiro):
#   [0 0, 0 1, 0 2]
#   [1 0, 1 1, 1 2]
#   [2 0, 2 1, 2 2]

# Horizontal = mesma lista, diferente índice
# Vertical = diferente lista, mesmo índice
# Diagonal = lista +- 1, índice +- 1
 
    # Mapeamento das linhas para vitória
    linhas = [
        [tabuleiro[0][0], tabuleiro[0][1], tabuleiro[0][2]], # Horizontal 0
        [tabuleiro[1][0], tabuleiro[1][1], tabuleiro[1][2]], # Horizontal 1
        [tabuleiro[2][0], tabuleiro[2][1], tabuleiro[2][2]], # Horizontal 2

        [tabuleiro[0][0], tabuleiro[1][0], tabuleiro[2][0]], # Vertical 0
        [tabuleiro[0][1], tabuleiro[1][1], tabuleiro[2][1]], # Vertical 1
        [tabuleiro[0][2], tabuleiro[1][2], tabuleiro[2][2]], # Vertical 2

        [tabuleiro[0][0], tabuleiro[1][1], tabuleiro[2][2]], # Diagonal A
        [tabuleiro[0][2], tabuleiro[1][1], tabuleiro[2][0]], # Diagonal B
    ]
    
    if ["X", "X", "X"] in linhas:
        return "X"
    elif ["O", "O", "O"] in linhas:
        return "O"
    return None

def mostrar_tabuleiro(tabuleiro):
    from os import system
    from os import name
    system('cls' if name == 'nt' else 'clear')

    cont = 0
    print("=-=- Jogo da Velha -=-=")
    print("  0   1   2  VERTICAL")
    for lista in tabuleiro:
        print(f"{cont} {lista[0]} | {lista[1]} | {lista[2]}")
        if cont < 2:
            print(f" ---+---+---")
        cont += 1

def main():
    tabuleiro = [   
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]
    cont = 0
    fim = False
    vencedor = None
        
    while fim == False and cont < 9:
        jogador = "X" if cont % 2 == 0 else "O"
        mostrar_tabuleiro(tabuleiro=tabuleiro)
        try:
            print(f"Jogador {jogador}, insira as coordenadas da sua jogada: ")
            x = int(input("Linha horizontal: "))
            y = int(input("Linha vertical: "))
            if tabuleiro[x][y] == " ":
                tabuleiro[x][y] = jogador
                cont += 1
                vencedor = verificar_linhas(tabuleiro=tabuleiro)

                if vencedor: fim = True
            else: print("\033[31mJá existe uma jogada nesta coordenada, tente novamente!\033[m\n")
        except IndexError: print("\033[31mERRO: Coordenada inexistente, tente novamente!\033[m\n")
        except ValueError: print("\033[31mERRO: O programa só aceita números digitados, tente novamente!\033[m\n")

    mostrar_tabuleiro(tabuleiro=tabuleiro)
    if vencedor: print(f"Fim de jogo, o vencedor foi o Jogador {vencedor}!")
    else: print(f"Fim de jogo, nenhum dos dois jogadores venceram!")

main()
