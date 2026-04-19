import sqlite3


def check_exposure():
    conn = sqlite3.connect('prudens_finance.db')
    cursor = conn.cursor()

    # Query que soma o valor investido por setor
    query = '''
    SELECT a.setor, SUM(p.quantidade * p.preco_medio) as total_investido
    FROM portfolio p
    JOIN ativos a ON p.ticker = a.ticker
    GROUP BY a.setor
    '''

    cursor.execute(query)
    data = cursor.fetchall()

    # Calcula o total geral para encontrar os percentuais
    total_patrimonio = sum([item[1] for item in data])

    # Formata o resultado como um dicionário
    exposicao = {setor: (valor / total_patrimonio) for setor, valor in data}

    conn.close()
    return total_patrimonio, exposicao


# Teste rápido
if __name__ == "__main__":
    total, exposicao = check_exposure()
    print(f"Patrimônio Total: R$ {total:.2f}")
    print(f"Exposição por Setor: {exposicao}")