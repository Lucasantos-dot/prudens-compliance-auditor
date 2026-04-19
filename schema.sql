-- 1. Cadastro de Ativos
CREATE TABLE ativos (
    ticker TEXT PRIMARY KEY,
    nome_empresa TEXT,
    setor TEXT
);

-- 2. Carteira Atual
CREATE TABLE portfolio (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticker TEXT,
    quantidade REAL,
    preco_medio REAL,
    FOREIGN KEY(ticker) REFERENCES ativos(ticker)
);

-- 3. Regras de Compliance (O que a Prudens vai auditar)
CREATE TABLE regras_risco (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tipo_regra TEXT, -- ex: 'max_concentracao_setor', 'max_ativo'
    alvo TEXT,       -- ex: 'Tecnologia'
    limite_percentual REAL -- ex: 0.20 para 20%
);