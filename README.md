# Misterio Doce - Cardápio Online Reformulado (v2)

Este projeto foi reestruturado para utilizar um banco de dados SQLite, uma arquitetura de views dinâmicas em um único `index.html`, e recebeu melhorias visuais e de interatividade significativas.

## Principais Melhorias (v2)

-   **Design Moderno e Profissional:**
    -   Nova paleta de cores, tipografia e layout responsivo aplicados em todo o site.
    -   Apresentação dos produtos na vitrine aprimorada.
    -   Design da área administrativa, carrinho e pagamento refinados para melhor experiência do usuário.
-   **Interatividade e Automação:**
    -   **Feedback Visual:** Notificações dinâmicas (toasts) para ações como adicionar ao carrinho e operações administrativas (adicionar, atualizar, deletar produtos).
    -   **Contador de Carrinho Dinâmico:** O ícone do carrinho no cabeçalho agora reflete a quantidade de itens (simulado no frontend, requer ajuste no backend para total sincronia via AJAX em cenários mais complexos).
    -   **Cabeçalho Fixo:** Para melhor navegação.
-   **Limpeza e Organização:**
    -   Templates HTML antigos foram removidos, mantendo apenas a estrutura de `index.html` com `views/` e `modals/`.

## Estrutura de Arquivos Principal

- `MisterioDoce/`
  - `app.py`: Arquivo principal da aplicação Flask.
  - `create_db.py`: Script para criar o banco de dados SQLite (`misteriodoce.db`).
  - `misteriodoce.db`: Arquivo do banco de dados SQLite.
  - `routes/`: Contém os blueprints para as diferentes rotas.
  - `services/`: Contém utilitários (`db_utils.py`).
  - `static/`:
    - `css/`: Arquivos de estilo (`index.css`, `admin.css`, `cart.css`, `payment.css`).
    - `imagens/`: Imagens gerais.
    - `uploads/`: Imagens dos produtos.
  - `templates/`:
    - `index.html`: Arquivo HTML principal que carrega as views.
    - `views/`: Snippets HTML para cada view.
    - `modals/`: Snippets HTML para os modais.
  - `requirements.txt`: Dependências Python.
  - `README.md`: Este arquivo.
  - `.env` (exemplo): Arquivo para variáveis de ambiente (ex: `SECRET_KEY`).

## Como Executar o Projeto

1.  **Ambiente Virtual (Recomendado)**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # Linux/macOS
    # venv\Scripts\activate    # Windows
    ```

2.  **Instalar Dependências**:
    Com o ambiente virtual ativado, instale as dependências listadas no `requirements.txt`:
    ```bash
    pip install -r requirements.txt
    ```
    Se o `requirements.txt` não estiver completo, as dependências principais são `Flask` e `python-dotenv`.

3.  **Criar o Banco de Dados**:
    Execute o script para criar o banco de dados SQLite. Navegue até o diretório `MisterioDoce/MisterioDoce/` e execute:
    ```bash
    python create_db.py
    ```
    Isso criará o arquivo `misteriodoce.db`.

4.  **Configurar Variáveis de Ambiente**:
    Crie um arquivo `.env` na raiz do projeto (`MisterioDoce/MisterioDoce/.env`) com:
    ```
    SECRET_KEY="sua_chave_secreta_aqui"
    ```

5.  **Executar a Aplicação Flask**:
    No diretório `MisterioDoce/MisterioDoce/`, execute:
    ```bash
    python app.py
    ```
    A aplicação estará disponível em `http://127.0.0.1:5000`.

## Funcionalidades Implementadas

-   Vitrine de Produtos moderna e responsiva.
-   Carrinho de Compras interativo.
-   Administração de Produtos com feedback visual aprimorado.
-   Fluxo de Pagamento (Simulado) com design atualizado.
-   Estrutura Unificada com `index.html` e views dinâmicas.

## Observações Adicionais

-   A atualização dinâmica do contador de itens do carrinho e o total do carrinho via JavaScript são simulações no frontend para algumas ações. Para uma sincronização perfeita e em tempo real sem recarregar a página (especialmente se o carrinho puder ser modificado em abas diferentes ou por processos de backend), as rotas do Flask relacionadas ao carrinho precisariam ser adaptadas para retornar JSON com o estado atualizado do carrinho, permitindo que o JavaScript atualize a interface de forma mais robusta via AJAX.
-   O feedback para operações no admin (adicionar, atualizar, deletar) usa toasts e um recarregamento da página para exibir a mensagem flash do Flask e atualizar a lista. Uma abordagem totalmente SPA (Single Page Application) para a área admin exigiria que o backend retornasse JSON e o frontend manipulasse a atualização da tabela dinamicamente.
-   A rota `/processar_compra` ainda é uma simulação básica. Para um sistema real, ela precisaria de lógica de processamento de pedido, salvamento no banco de dados, etc.

Este README fornece um guia atualizado. Explore e modifique o código conforme suas necessidades.
