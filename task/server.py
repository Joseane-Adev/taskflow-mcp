#criando servidor
from fastmcp import FastMCP
from database import conectar_banco
from tools import criar_tarefa, listar_tarefas, atualizar_tarefa,deletar_tarefa, tarefa_concluida

mcp = FastMCP('taskflow-mcp')
conectar_banco() #chama a conexão do banco

#registrar a ferramenta
mcp.tool()(criar_tarefa)
mcp.tool()(listar_tarefas)
mcp.tool()(atualizar_tarefa)
mcp.tool()(deletar_tarefa)
mcp.tool()(tarefa_concluida)

if __name__ == "__main__":
    mcp.run() #inicializa servidor