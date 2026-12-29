import sqlite3

#conexao com o banco de dados
def conectar_banco():

    conexao = sqlite3.connect("tarefas.db")
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS tarefas
        (id INTEGER PRIMARY KEY,
        titulo TEXT NOT NULL,
        descricao TEXT NOT NULL,
        concluida INTEGER)
        
        
        """)
    conexao.commit() #CONFIRMA ALTERAÇOES
    conexao.close()

