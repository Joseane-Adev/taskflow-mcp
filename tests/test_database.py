import sqlite3

from task.database import conectar_banco

#teste
def test_criar_banco_tabela(tmp_path, monkeypatch):
    #executa a função em uma pasta temporária
    monkeypatch.chdir(tmp_path)

    #funçao do banco
    conectar_banco()

    #verifica se o banco foi criado
    caminho_banco = tmp_path / "tarefas.db"

    assert caminho_banco.exists()

    #verifica se a table existe

    with sqlite3.connect(caminho_banco)as conexao:
        cursor = conexao.execute(
            "SELECT name FROM sqlite_master "
            "WHERE type = 'table' AND name = 'tarefas'"
)
        resultado = cursor.fetchone()

    assert resultado is not None
    assert resultado[0] == "tarefas"