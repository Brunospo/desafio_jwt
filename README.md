# 📦 API de Pedidos com JWT

Projeto desenvolvido como desafio da [Rocketseat](https://www.rocketseat.com.br/), com o objetivo de implementar uma **API RESTful com autenticação JWT**, onde usuários podem se registrar, autenticar e gerenciar seus próprios pedidos.

---

## 🧾 Objetivo

- Permitir que usuários se registrem e façam login.
- Após login, o usuário recebe um **JWT** com suas informações.
- Com o token JWT, o usuário pode **criar** e **listar** seus próprios pedidos.
- Os dados dos pedidos são protegidos: **um usuário só pode ver os seus próprios**.
- Banco de dados usado: **PostgreSQL**.
- Suporte à execução via **Docker Compose**.

---

## 🔐 Autenticação JWT

O JWT gerado após o login contém apenas o:

- `username`: Nome do usuário.

---

## 🔗 Endpoints da API

| Método | Rota | Descrição |
|--------|------|-----------|
| `POST` | `/api/v1/user/registry` | Registro de novo usuário |
| `POST` | `/api/v1/user/login` | Login e geração do token JWT |
| `POST` | `/api/v1/user/<username>/order/create` | Criação de novo pedido (autenticado) |
| `GET`  | `/api/v1/user/<username>/order/list` | Listagem dos pedidos do usuário (autenticado) |

> ⚠️ Endpoints protegidos exigem header:
>
> ``` markdown
> Authorization: Bearer <seu-token-jwt>
> ```

---

## 🧱 Banco de Dados: PostgreSQL

### Tabela: `users`

| Campo     | Tipo     |
|-----------|----------|
| `id`      | SERIAL (PK) |
| `username` | TEXT    |
| `password` | TEXT    |

### Tabela: `orders`

| Campo       | Tipo         |
|-------------|--------------|
| `id`        | SERIAL (PK)  |
| `description` | TEXT       |
| `created_at` | TIMESTAMP   |
| `user_id`     | INTEGER (FK → users.id) |

---

## ⚙️ Variáveis de Ambiente (.env)

Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

```env
# URL de conexão com o PostgreSQL (via Docker Compose)
DATABASE_URL=postgresql://POSTGRES_USER:POSTGRES_PASSWORD@DOCKER_COMPOSER_SERVICE_NAME:5432/POSTGRES_DB

# Credenciais do PostgreSQL
POSTGRES_USER=
POSTGRES_PASSWORD=
POSTGRES_DB=

# Configurações do JWT
KEY=         # Chave secreta para assinar os tokens
ALGORITHM=HS256  # Algoritmo usado (exemplo: HS256)
JWT_MINUTS=30    # Tempo de expiração do token em minutos
```

---

## 🐳 Executando com Docker Compose

1. Clone o repositório:
  
    ```bash
      git clone https://github.com/seu-usuario/nome-do-repositorio.git
      cd nome-do-repositorio
    ```

2. Configure o arquivo ``.env`` conforme explicado acima.

3. Suba os containers com:

    ```bash
      docker-compose up --build
    ```

4. A API estará disponível em:

    ```markdown
      http://localhost:5000
      ```

---

## ✅ Checklist de Implementação

- [x] Autenticação JWT com login que retorna token com ID e nome

- [x] Endpoints protegidos com autenticação via token

- [x] Listagem de pedidos por usuário autenticado

- [x] Criação de pedidos por usuário autenticado

- [x] Isolamento de dados por usuário

- [x] Banco de dados PostgreSQL com tabelas relacionais

- [x] Estruturação do projeto com arquitetura MVC

- [x] Testes unitários para funcionalidades

---

## 🧠 Tecnologias e Conceitos

- 🐍 Python 3

- 🔥 Flask

- 🧾 JWT (PyJWT)

- 🗃 PostgreSQL

- 🐳 Docker + Docker Compose

- 🧱 SQLAlchemy / Raw SQL

- 🧪 Testes unitários (em breve)

- 🧠 Arquitetura MVC

---

## 👨‍💻 Como Rodar Localmente (sem Docker)

1. Crie um ambiente virtual:

    ```bash
      python -m venv venv
      source venv/bin/activate  # Linux/macOS
      venv\Scripts\activate     # Windows
    ```

2. Instale as dependências:

    ```bash
      pip install -r requirements.txt
    ```

3. Configure o ``.env``.

4. Execute o app:

    ```bash
      python run.py
    ```

---

## 💼 Sobre o Projeto

- Este projeto é um desafio da Rocketseat para praticar:

- Autenticação com JWT

- Uso de banco de dados relacional (PostgreSQL)

- Arquitetura MVC

- Testes e boas práticas com Flask

- Containerização com Docker
