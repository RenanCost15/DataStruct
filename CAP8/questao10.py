"""Capítulo 8 — Projeto 10: quando a fila é melhor no retrocesso.

Uma fila realiza busca em largura. Ela é mais eficiente quando a meta tende a
estar perto do estado inicial ou quando se deseja o caminho com o menor número
de transições em um espaço não ponderado. Exemplos: menor número de movimentos
em um labirinto, menor cadeia de conexões numa rede ou estados alcançáveis em
poucos passos. A pilha realiza busca em profundidade e pode seguir cedo um ramo
longo e improdutivo; costuma usar menos memória e pode ser vantajosa quando as
soluções são profundas. A fila pode consumir muito mais memória porque retém
todos os estados de uma fronteira inteira.
"""

if __name__ == "__main__":
    print(__doc__)
