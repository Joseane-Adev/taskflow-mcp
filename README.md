# 🚀 Gerenciador de Tarefas com Python e MCP

<p align="center">
  **Gerenciando tarefas por meio de um agente de Inteligência Artificial.**
</p>

<p align="center">
  ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
  ![SQLite3](https://img.shields.io/badge/SQLite3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
  ![MCP](https://img.shields.io/badge/MCP-Model_Context_Protocol-6A5ACD?style=for-the-badge)
</p>

---

## 📌 Sobre o projeto

Este projeto consiste no desenvolvimento de um gerenciador de tarefas utilizando **Python, SQLite3 e Model Context Protocol (MCP)**.

O objetivo é permitir que um agente de Inteligência Artificial interaja com tarefas por meio de ferramentas disponibilizadas pelo servidor MCP.

## ⚙️ Funcionalidades

- 📝 Criar tarefas;
- 📋 Listar tarefas cadastradas;
- ✏️ Atualizar tarefas;
- 🗑️ Excluir tarefas;
- ✅ Marcar tarefas como concluídas.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Descrição |
|---|---|
| 🐍 Python | Linguagem utilizada no desenvolvimento. |
| 🗄️ SQLite3 | Banco de dados para armazenamento das tarefas. |
| 🤖 MCP | Protocolo de comunicação entre agentes de IA e ferramentas. |

## 💾 Banco de dados

O projeto utiliza **SQLite3** para armazenar as tarefas de forma persistente, permitindo que as informações permaneçam salvas mesmo após o encerramento do servidor.

## 🛡️ Tratamento de exceções

As operações com o banco de dados possuem tratamento de exceções para lidar com possíveis erros durante a execução.

São utilizados recursos como `try`, `except`, `commit()` e `rollback()`, além do gerenciamento de conexões e cursores.

## 📊 Status do projeto

🚧 **Em desenvolvimento**

## 🎯 Próxima etapa

- [ ] Implementação de testes automatizados.

---

<p align="center">
  Desenvolvido com 💙, Python e muita dedicação!
</p>