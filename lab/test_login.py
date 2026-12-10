import sqlite3
import unittest
from app_fixed import login

class LoginTest(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(':memory:')
        self.addCleanup(self.db.close)
        self.db.execute('CREATE TABLE usuarios (nome TEXT, senha TEXT)')
        self.db.execute('INSERT INTO usuarios VALUES (?, ?)', ('aluno', 'demo'))
    def test_valid(self):
        self.assertTrue(login(self.db, 'aluno', 'demo'))
    def test_invalid(self):
        self.assertFalse(login(self.db, 'aluno', 'errada'))
    def test_special_character(self):
        self.assertFalse(login(self.db, "O'Neil", 'demo'))

    def test_unknown_user(self):
        self.assertFalse(login(self.db, 'desconhecido', 'demo'))

    def test_registered_user_with_apostrophe(self):
        usuario = "O'Neil"
        self.db.execute('INSERT INTO usuarios VALUES (?, ?)', (usuario, 'demo'))
        self.assertTrue(login(self.db, usuario, 'demo'))

    def test_password_with_quotes(self):
        senha = 'demo\' "com aspas"'
        self.db.execute('INSERT INTO usuarios VALUES (?, ?)', ('outro_aluno', senha))
        self.assertTrue(login(self.db, 'outro_aluno', senha))

if __name__ == '__main__':
    unittest.main()
