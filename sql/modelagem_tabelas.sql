-- Modelagem inicial de tabelas para os estudos de Engenharia de Dados.
-- Execute no PostgreSQL depois de configurar a conexão no .env.

CREATE TABLE IF NOT EXISTS clientes (
    id        SERIAL PRIMARY KEY,
    nome      VARCHAR(120) NOT NULL,
    email     VARCHAR(160) UNIQUE,
    criado_em TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS pedidos (
    id         SERIAL PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES clientes (id),
    valor      NUMERIC(12, 2) NOT NULL CHECK (valor >= 0),
    status     VARCHAR(30) NOT NULL DEFAULT 'pendente',
    criado_em  TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_pedidos_cliente_id ON pedidos (cliente_id);
