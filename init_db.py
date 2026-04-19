import sqlite3


def init_db():
    conn = sqlite3.connect('prudens_finance.db')
    cursor = conn.cursor()

    # Criação das tabelas
    cursor.executescript('''
        CREATE TABLE IF NOT EXISTS ativos (
            ticker TEXT PRIMARY KEY,
            nome_empresa TEXT,
            setor TEXT
        );

        CREATE TABLE IF NOT EXISTS portfolio (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticker TEXT,
            quantidade REAL,
            preco_medio REAL,
            FOREIGN KEY(ticker) REFERENCES ativos(ticker)
        );

        CREATE TABLE IF NOT EXISTS regras_risco (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo_regra TEXT,
            alvo TEXT,
            limite_percentual REAL
        );
    ''')

    # Dados de exemplo
    cursor.execute("INSERT OR IGNORE INTO ativos VALUES ('PETR4', 'Petrobras', 'Energia')")
    cursor.execute(
        "INSERT OR IGNORE INTO regras_risco (tipo_regra, alvo, limite_percentual) VALUES ('max_concentracao_setor', 'Energia', 0.30)")

    conn.commit()
    conn.close()
    print("Banco de dados inicializado com sucesso!")


if __name__ == "__main__":
    init_db()