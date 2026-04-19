import sqlite3

def populate_db():
    conn = sqlite3.connect('prudens_finance.db')
    cursor = conn.cursor()

    # 1. Popular Ativos
    ativos = [
        ('PETR4', 'Petrobras', 'Energia'),
        ('VALE3', 'Vale', 'Mineração'),
        ('ITUB4', 'Itaú Unibanco', 'Financeiro'),
        ('AAPL', 'Apple', 'Tecnologia'),
        ('MSFT', 'Microsoft', 'Tecnologia')
    ]
    cursor.executemany("INSERT OR IGNORE INTO ativos VALUES (?, ?, ?)", ativos)

    # 2. Popular Portfolio (Quantidade e Preço Médio)
    portfolio = [
        ('PETR4', 100, 35.50), # 3.550,00
        ('VALE3', 50, 60.00),  # 3.000,00
        ('ITUB4', 200, 30.00), # 6.000,00
        ('AAPL', 10, 150.00),  # 1.500,00
        ('MSFT', 15, 300.00)   # 4.500,00
    ]
    cursor.executemany("INSERT INTO portfolio (ticker, quantidade, preco_medio) VALUES (?, ?, ?)", portfolio)

    # 3. Popular Regras de Risco
    regras = [
        ('max_concentracao_setor', 'Tecnologia', 0.25), # Limite de 25% para Tecnologia
        ('max_concentracao_setor', 'Energia', 0.20)     # Limite de 20% para Energia
    ]
    cursor.executemany("INSERT INTO regras_risco (tipo_regra, alvo, limite_percentual) VALUES (?, ?, ?)", regras)

    conn.commit()
    conn.close()
    print("Dados inseridos com sucesso!")

if __name__ == "__main__":
    populate_db()