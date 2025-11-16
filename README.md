# 📝 CRUD Simples com Flask e SQLite

Este é um projeto de aplicação web simples que demonstra as operações básicas de um **CRUD** (Create, Read, Update, Delete).

A aplicação é construída em Python usando o micro-framework **Flask** e armazena os dados (uma lista de usuários) em um banco de dados **SQLite**.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **Flask:** Para o servidor web e gerenciamento de rotas.
* **SQLite:** Para o armazenamento de dados.
* **Jinja2:** (Integrado ao Flask) Para renderizar as páginas HTML.
* **HTML / CSS:** Para a interface de usuário.

---

## 🧭 Rotas Principais

A aplicação é um site web monolítico (serve HTML) e não uma API JSON pura. As rotas são:

* **`GET /`**
  * **Descrição:** Exibe a lista de todos os usuários e o formulário para adicionar um novo.
* **`POST /`**
  * **Descrição:** Recebe os dados do formulário para criar um novo usuário no banco.
* **`GET /edit/<int:id>`**
  * **Descrição:** Exibe a página de edição para um usuário específico.
* **`POST /update/<int:id>`**
  * **Descrição:** Recebe os dados do formulário para atualizar um usuário existente.
* **`POST /delete/<int:id>`**
  * **Descrição:** Rota que deleta um usuário específico do banco.

---

## 🚀 Como Rodar Localmente

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/iniV2k/crud-flask.git](https://github.com/iniV2k/crud-flask.git)
    cd crud-flask
    ```

2.  **Crie e ative um ambiente virtual:**
    ```bash
    # Criar o ambiente
    python -m venv .venv
    
    # Ativar no Windows (PowerShell/CMD)
    .\.venv\Scripts\activate
    
    # Ativar no Linux/Mac (Bash)
    source .venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Rode o servidor de desenvolvimento:**
    ```bash
    python app.py
    ```
    O banco de dados (`database.db`) será criado automaticamente na primeira execução.

5.  **Acesse a aplicação:**
    Abra seu navegador e acesse `http://127.0.0.1:5000`.

---

## 👨‍💻 Autor

Feito por **Vinicius Ribeiro** :D