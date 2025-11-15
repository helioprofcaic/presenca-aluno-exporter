# Exportador de Dados de Alunos

Uma aplicação web Flask para visualizar dados de alunos, informações de turmas e gerar QR codes para controle de presença.

## Visão Geral

Este projeto fornece uma interface web simples e intuitiva para explorar dados de alunos e turmas a partir de arquivos locais (`.csv` e `.json`). Ele foi projetado para ser uma ferramenta administrativa leve, permitindo a rápida consulta e a geração de materiais para impressão.

## Funcionalidades

- **Relatório de Alunos:** Visualização de todos os alunos, agrupados por suas respectivas turmas.
- **Filtros Dinâmicos:** Filtre a visualização do relatório por turma ou busque por um aluno específico pelo nome ou RA.
- **Página de Impressão:** Uma página dedicada (`/print`) otimizada para impressão em massa de QR codes.
- **Filtros de Impressão:** A página de impressão também permite filtrar por turma ou RA para selecionar quais QR codes gerar.
- **Segurança:** O RA do aluno não é exibido em texto claro na página de impressão, apenas codificado no QR code.
- **API de Dados:** Um endpoint `/api/data` fornece todos os dados necessários para o frontend, facilitando futuras expansões.

## Estrutura do Projeto

```
presenca-aluno-exporter/
│
├── static/
│   ├── css/
│   │   ├── style.css       # Estilos para a página principal
│   │   └── print.css       # Estilos para a página de impressão
│   └── js/
│       ├── main.js         # Lógica da página principal
│       └── print.js        # Lógica da página de impressão
│
├── templates/
│   ├── index.html          # Template da página principal
│   └── print.html          # Template da página de impressão
│
├── docs/                   # Documentação adicional
│
├── app.py                  # Lógica principal da aplicação Flask
├── requirements.txt        # Dependências do Python
└── README.md               # Este arquivo
```

## Instalação e Execução

### Pré-requisitos

- Python 3.8+
- pip

### Passos para Instalação

1.  **Clone o repositório:**
    ```bash
    git clone <url-do-repositorio>
    cd presenca-aluno-exporter
    ```

2.  **Crie e ative um ambiente virtual:**
    ```bash
    # Windows
    python -m venv .venv
    .venv\Scripts\activate

    # macOS / Linux
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

### Executando a Aplicação

1.  **Inicie o servidor Flask:**
    ```bash
    python app.py
    ```

2.  **Acesse no navegador:**
    Abra seu navegador e acesse as seguintes URLs:
    - **Relatório Principal:** `http://127.0.0.1:5000/`
    - **Página de Impressão:** `http://127.0.0.1:5000/print`

## Fonte de Dados

A aplicação utiliza os seguintes arquivos, que devem estar localizados na estrutura de pastas correta em relação à raiz do projeto:
- **Alunos:** `../presenca-aluno/alunos.csv`
- **Turmas e Disciplinas:** `../presenca-aluno/data/turmas-com-disciplinas.json`
- **QR Codes:** As imagens de QR code devem estar no diretório `../qrcodes/`.
