"""Exemplo intencionalmente inseguro, exclusivamente em memória e com dados fictícios."""
import sqlite3

def login(db, usuario, senha):
    sql = f"SELECT 1 FROM usuarios WHERE nome = '{usuario}' AND senha = '{senha}'"
    return db.execute(sql).fetchone() is not None
