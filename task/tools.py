import sqlite3
from database import conectar_banco
from contextlib import closing
#ferramentas
#create = criar tarefa
lista_tarefas = []

def criar_tarefa(titulo: str, descricao: str)  -> str:
    """Criar tarefa
    Args:
        titulo (str): nome da tarefa
        descricao (str): descrição da tarefa
    validação: verificar se o titulo está vazio
    ou se se tem espaços, irá retornar campo obrigatorio.
    O Dicionário tarefa , vai posicionar cada campo
    Returns:
        str: mensagem de sucesso e o id da tarefa
    """

    nome_titulo = titulo
    texto_descricao = descricao

    if not nome_titulo or not nome_titulo.strip():
        return 'Campo obrigatório'

    conexao = None
    cursor = None
    try:
        conexao = sqlite3.connect("tarefas.db")
        cursor = conexao.cursor()
        cursor.execute('''
                insert into tarefas (titulo, descricao, concluida)
                values(?,?,?)
        
                ''', (nome_titulo, texto_descricao, False))
        id_tarefa = cursor.lastrowid # id automatico
        conexao.commit()
    except sqlite3.Error:
        if conexao is not None:
            conexao.rollback() #desfaz em caso de erro
        return "Erro ao criar tarefa"
    finally:
        if cursor is not None:
            cursor.close()
        if conexao is not None:
            conexao.close()

    return f'Tarefa criada com sucesso: {id_tarefa}'


#funçao read
def listar_tarefas() -> list[dict]:

    """Listar tarefas

    Returns:
        _list[dict]: retorna a lista com as tarefas
    """
    
    with closing(sqlite3.connect("tarefas.db")) as conexao:
        conexao.row_factory = sqlite3.Row
        with conexao:
            with closing(conexao.cursor())as cursor:
                
                try:
                    cursor.execute(
                        "select * from tarefas"
                    )
                    #list comprehension
                    """
                     var = resultados_tarefas armazena os registros trasformados em dict[var=tareafs cadastradas] o for
                    percorrendo cada registro recuperados pelo fetchall() no banco
                        """
                    resultado_tarefas = [
                        dict(tarefas_cadastradas)
                        for tarefas_cadastradas in cursor.fetchall()
                    ]
                    if resultado_tarefas == []:
                        return "Não tem tarefas cadastradas"
                    
                except sqlite3.Error:
                        return "Erro ao listar"

                return resultado_tarefas

    
#atualizar
def atualizar_tarefa(id:int, nome_titulo: str, nova_descricao: str) -> str:

    """Atualiza o título e a descrição de uma tarefa existente."""
    with closing(sqlite3.connect("tarefas.db")) as conexao:
            with conexao:
                with closing(conexao.cursor()) as cursor:
                    try:
                        query = """
                            update tarefas
                            set titulo = :titulo, descricao = :descricao
                            where id = :id
                            """
                        parametros = {"id": id, "titulo": nome_titulo, "descricao": nova_descricao}

                        cursor.execute(query, parametros)

                        if cursor.rowcount == 1:
                            conexao.commit()
                            return "Tarefa atualizada"
                        else:
                            return "Tarefa não encontrada"
                    except sqlite3.Error as erro:
                        conexao.rollback()
                        return f"Erro ao atualizar: {erro}"
   
        
#delete
def deletar_tarefa(id:int) ->str:
    """Deletar tarefa

    Args:
        
    Returns:
        str: excluido ou não encontrado
    """
    with closing(sqlite3.connect("tarefas.db")) as conexao:
        with conexao:
            with closing(conexao.cursor()) as cursor:

                try:
                    cursor.execute(
                        """
                        delete from tarefas
                        where id = ?
                        """ , (id,))
                    if cursor.rowcount == 1:
                        return "Tarefa excluída"
                    else:
                        return "Tarefa não encontrada"
                except sqlite3.Error as erro:
                    conexao.rollback()
                    return f'Não foi possível excluir: {erro}'

                

#tarefa concluida
def tarefa_concluida(id: int) -> str:
    """Atualiza a tarefa para concluida."""
    #procurar a tarefa na lista
    with closing(sqlite3.connect("tarefas.db")) as conexao:
        with conexao:
            conexao.row_factory = sqlite3.Row #permite acessar campos pelo nome das colunas
            with closing(conexao.cursor())as cursor:
                try:
                    cursor.execute(
                        """
                        select concluida
                        from tarefas
                        where id = ?

                        """ , (id,)
                    )
                    resultado_tarefa = cursor.fetchone()# retorna uma linha quando encontra a tarefa
                    if resultado_tarefa is None:
                        return "Tarefa não existe!"
                    if resultado_tarefa["concluida"] == 1:
                        return "Tarefa já concluída"
     
                    cursor.execute(
                                        """
                                        update tarefas
                                        set concluida = 1
                                        where id = ?
                                        """ ,(id,) # lembre-se valor posicional ? , é uma tupla use , depois do parametro
                    
                                    )
                    if cursor.rowcount == 1:
                        return "Tarefa concluída"
                except sqlite3.Error as erro:
                    conexao.rollback()
                    return f"Erro - Nenhuma alteração realizada: {erro}"