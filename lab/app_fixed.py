"""Demonstração de parametrização; senhas fictícias, não usar em produção."""
def login(db, usuario, senha):
    return db.execute('SELECT 1 FROM usuarios WHERE nome = ? AND senha = ?', (usuario, senha)).fetchone() is not None
