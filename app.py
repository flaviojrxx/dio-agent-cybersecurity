import sqlite3


def autenticar_usuario(usuario, senha):
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()

    # Consulta parametrizada para mitigar SQL Injection
    query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"
    cursor.execute(query, (usuario, senha))

    resultado = cursor.fetchone()
    conn.close()
    return resultado is not None
