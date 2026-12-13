import sqlite3


def fazer_login(usuario, senha):
    """Autentica sem interpolar dados fornecidos pelo usuário no SQL."""
    conexao = None
    try:
        conexao = sqlite3.connect("banco de dados.db")
        cursor = conexao.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
            (usuario, senha),
        )
        resultado = cursor.fetchone()
    except sqlite3.Error:
        return "Acesso Negado"
    finally:
        if conexao is not None:
            conexao.close()

    return "Acesso Permitido" if resultado is not None else "Acesso Negado"
