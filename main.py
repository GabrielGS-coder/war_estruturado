# main.py
import random
import time

# MATRIZ DO TABULEIRO (20 linhas x 10 colunas)
LINHAS = 20
COLUNAS = 10

tabuleiro = [[0 for _ in range(COLUNAS)] for _ in range(LINHAS)]

# PEÇAS DO TETRIS (Tetrominos)
pecas = {
    "I": [[1, 1, 1, 1]],
    "O": [[1, 1],
          [1, 1]],
    "T": [[1, 1, 1],
          [0, 1, 0]],
    "L": [[1, 0],
          [1, 0],
          [1, 1]],
    "J": [[0, 1],
          [0, 1],
          [1, 1]],
    "S": [[0, 1, 1],
          [1, 1, 0]],
    "Z": [[1, 1, 0],
          [0, 1, 1]]
}

def imprimir(tab):
    """Mostra o tabuleiro no terminal."""
    for linha in tab:
        print("".join(["⬜" if cel == 0 else "🟥" for cel in linha]))
    print("-" * 20)

def rotacionar(peca):
    """Rotaciona a peça 90 graus usando zip (estrutura de dados importante!)."""
    return [list(l) for l in zip(*peca[::-1])]

def pode_colocar(peca, linha, coluna):
    """Verifica se a peça pode ser colocada em uma posição."""
    for i in range(len(peca)):
        for j in range(len(peca[0])):
            if peca[i][j] == 1:
                if (linha + i >= LINHAS or
                    coluna + j < 0 or
                    coluna + j >= COLUNAS or
                    tabuleiro[linha + i][coluna + j] == 1):
                    return False
    return True

def colocar(peca, linha, coluna):
    """Coloca a peça na matriz do tabuleiro."""
    for i in range(len(peca)):
        for j in range(len(peca[0])):
            if peca[i][j] == 1:
                tabuleiro[linha + i][coluna + j] = 1

def simular_queda(peca):
    """Simula a queda de uma peça até ela travar."""
    coluna = random.randint(0, COLUNAS - len(peca[0]))
    linha = 0

    # Tenta rotacionar aleatoriamente
    if random.choice([True, False]):
        peca = rotacionar(peca)

    # Queda linha a linha
    while pode_colocar(peca, linha + 1, coluna):
        linha += 1
        time.sleep(0.02)

    colocar(peca, linha, coluna)

def remover_linhas_completas():
    """Remove linhas completas e puxa as demais para baixo."""
    global tabuleiro
    nova = [linha for linha in tabuleiro if any(c == 0 for c in linha)]
    linhas_removidas = LINHAS - len(nova)

    for _ in range(linhas_removidas):
        nova.insert(0, [0] * COLUNAS)

    tabuleiro = nova

def main():
    print("SIMULAÇÃO TETRIS - ESTRUTURA DE DADOS\n")

    for _ in range(10):  # 10 peças caindo
        peca = random.choice(list(pecas.values()))
        simular_queda(peca)
        remover_linhas_completas()
        imprimir(tabuleiro)
        time.sleep(0.2)

    print("Simulação finalizada.")

if __name__ == "__main__":
    main()
