# 📚 Documentação Técnica - Exportador de Dados de Alunos

Este documento fornece uma visão técnica detalhada da arquitetura, componentes e fluxo de dados da aplicação.

---

## 1. 🏗️ Visão Geral da Arquitetura

A aplicação segue um modelo **Cliente-Servidor (Desacoplado)**, onde a lógica de apresentação (Frontend) e a lógica de dados (Backend) são separadas.

### 💻 Frontend (Cliente)

* **Tecnologias:** HTML, CSS e **JavaScript** (`main.js`, `print.js`).
* **Responsabilidades:** Roda no navegador, manipula o **DOM**, gerencia a **interação do usuário** (filtros, busca) e faz chamadas **assíncronas** (via JavaScript) ao endpoint `/api/data`.

### 🌐 Backend (Servidor)

* **Tecnologias:** **Flask** (`app.py`), **Pandas** (para processamento de dados).
* **Responsabilidades:** Atua como servidor web, serve arquivos estáticos, **lê e processa dados** de fontes locais (CSV/JSON), e expõe a **API REST** para o frontend.
* **Benefício:** O desacoplamento torna o sistema mais **modular** e **fácil de manter**, pois a lógica de dados é independente da interface.

---

## 2. ⚙️ Backend (`app.py`)

O `app.py` é o coração da aplicação, responsável pela gestão das rotas e processamento dos dados.

### Rotas da Aplicação (Endpoints)

| Rota | Método | Função |
| :--- | :--- | :--- |
| `/` | `GET` | Renderiza a página principal do relatório de alunos (`index.html`). |
| `/print` | `GET` | Renderiza a página otimizada para impressão de QR codes (`print.html`). |
| `/api/data` | `GET` | **Endpoint principal.** Processa e agrupa os dados de turmas e alunos e os retorna como uma resposta **JSON**. |
| `/qrcodes/<filename>` | `GET` | Serve arquivos de imagem de QR code (`.png`) do diretório `qrcodes`. |

### Lógica de Carregamento de Dados (Pandas)

A biblioteca **Pandas** é utilizada para leitura e manipulação eficiente dos arquivos de dados:

* `load_alunos_data(csv_path)`: Lê o arquivo `alunos.csv`, seleciona colunas e retorna uma lista de dicionários (alunos).
* `load_turmas_data(json_path)`: Lê o arquivo `turmas-com-disciplinas.json`, processa turmas e disciplinas, e retorna um dicionário de turmas.

---

## 3. 🖥️ Frontend

O frontend é dividido em dois módulos JavaScript principais.

### Página Principal (`index.html` & `js/main.js`)

* **`main.js`** orquestra o relatório:
    * **Busca:** Inicia chamando `/api/data`.
    * **Filtros:** Popula o seletor de turmas.
    * **Renderização:** A função `renderReport()` aplica os filtros (turma, nome/RA) e gera dinamicamente o HTML dos cartões de alunos.

### Página de Impressão (`print.html` & `js/print.js`)

* **Foco:** Layout otimizado para o fluxo de impressão.
* **`print.js`:** Renderiza uma **grade de "cartões de QR code"**, exibindo **apenas o nome do aluno e a imagem do QR code** (omite o RA em texto por questões de privacidade).
* **CSS (`print.css`):** Contém regras **`@media print`** para definir um layout de impressão (ex: 3 colunas por página) e ocultar elementos de interface (classe `.no-print`).

---

## 4. 🗃️ Estrutura dos Dados de Entrada

A estrutura de dados é crítica para o correto funcionamento da aplicação.

### `alunos.csv` (CSV)

Um arquivo CSV com as seguintes colunas obrigatórias:

| Coluna | Descrição | Importância |
| :--- | :--- | :--- |
| **`id_aluno`** | Registro Acadêmico (RA). | **Chave única** e referência para o QR code. |
| `nome` | Nome completo do aluno. | Exibição no cartão. |
| **`codigo_turma`** | Código numérico da turma. | **Chave de ligação** com o arquivo JSON. |

### `turmas-com-disciplinas.json` (JSON)

Um arquivo JSON que contém uma lista de objetos (turmas).

> **Estrutura Chave:** A estrutura é aninhada. Cada objeto de turma contém a lista de suas `disciplinas`.

```json
[
  {
    "codigoTurma": "294815",
    "nomeTurma": "DESENVOLVIMENTO DE SISTEMAS",
    "disciplinas": [
      {
        "codigoDisciplina": "COMPUTACAO",
        "nomeDisciplina": "COMPUTAÇAO"
      }
    ]
  }
]
```

---

## 5. 💡 Oportunidades de Melhoria (Roadmap)

| Área | Melhoria Sugerida | Benefício |
| :--- | :--- | :--- |
| **Geração** | Implementar **Geração Dinâmica de QR Code**. | Elimina a necessidade de pré-gerar arquivos e reduz o tamanho do repositório. |
| **Performance** | Migração para **Banco de Dados** (ex: SQLite). | Melhoria de performance e gestão mais robusta dos dados. |
| **Segurança** | Adicionar **Autenticação** e Login. | Protege o acesso aos dados sensíveis dos alunos. |
| **Usabilidade** | Implementar **Paginação** e **Opções de Ordenação**. | Melhora a experiência do usuário em turmas com muitos alunos. |
| **Funcionalidade** | Adicionar **Envio por E-mail** do QR code individual. | Automatiza a distribuição do código para o aluno. |