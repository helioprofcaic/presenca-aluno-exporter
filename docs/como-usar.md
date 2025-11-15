# Como Usar o Relatório de Alunos 📖

Este guia rápido mostra como utilizar as funcionalidades principais da aplicação para visualizar e imprimir informações dos alunos.

A aplicação possui duas telas principais:
1.  **Relatório Principal:** Para visualizar todos os alunos e suas informações.
2.  **Página de Impressão:** Para gerar e imprimir os QR codes dos alunos.

---

## A Página Principal (Relatório) 🖥️

Ao acessar a aplicação, você verá a página principal. Nela, os alunos são convenientemente agrupados por turma, facilitando a visualização.

<img src="assets/screenshot_tela01.png" alt="Imagem da tela principal mostrando as turmas agrupadas" style="display: block; margin-left: auto; margin-right: auto; max-width: 70%; height: auto; border: 2px solid #ddd; border-radius: 8px; margin-top: 10px; margin-bottom: 20px;">

### Usando os Filtros 🔍

No topo da página, você encontrará uma barra de filtros que torna a busca por informações muito mais rápida e interativa.

<img src="assets/screenshot_tela01_barra.png" alt="Imagem da barra de filtros" style="display: block; margin-left: auto; margin-right: auto; max-width: 100%; height: auto; border: 2px solid #ddd; border-radius: 8px; margin-top: 10px; margin-bottom: 20px;">

#### 1. Filtrar por Turma 🏫

-   **O que faz?** Permite que você exiba apenas os alunos de uma turma específica.
-   **Como usar?** Clique no menu suspenso ao lado de "Filtrar por Turma" e selecione a turma desejada. A lista será atualizada automaticamente para mostrar apenas os alunos daquela turma. Para ver todas as turmas novamente, basta selecionar a opção "Todas as Turmas".

#### 2. Buscar por Nome ou RA 🧑‍🎓

-   **O que faz?** Permite encontrar um ou mais alunos específicos rapidamente.
-   **Como usar?** Comece a digitar o nome ou o número do RA (Registro Acadêmico) do aluno no campo "Buscar por Nome/RA". A lista se ajustará em tempo real, mostrando apenas os alunos que correspondem à sua busca.

---

## A Página de Impressão 📄

Para acessar a página de impressão, adicione `/print` ao final do endereço no seu navegador (ex: `http://127.0.0.1:5000/print`).

Esta página foi projetada para facilitar a impressão dos QR codes dos alunos, que podem ser usados para o controle de presença.

<img src="assets/screenshot_telaprint01.png" alt="Imagem da tela de impressão com a grade de QR codes" style="display: block; margin-left: auto; margin-right: auto; max-width: 80%; height: auto; border: 2px solid #ddd; border-radius: 8px; margin-top: 10px; margin-bottom: 20px;">

### Funcionalidades da Página de Impressão ✨

-   **Filtros:** Assim como na página principal, você pode filtrar por turma ou por um RA específico para selecionar exatamente quais alunos deseja imprimir.
-   **Layout de Impressão:** A página exibe os alunos em um formato de "cartão", contendo apenas o **nome do aluno** e seu **QR code**. Por segurança e privacidade, o número do RA não é impresso em texto.
-   **Botão Imprimir 🖨️:** Ao clicar no botão "Imprimir", a caixa de diálogo de impressão do seu navegador será aberta. A página já está formatada para uma impressão otimizada em papel, organizando vários cartões por folha.

<img src="assets/print01.png" alt="Imagem mostrando a pré-visualização de impressão do navegador" style="display: block; margin-left: auto; margin-right: auto; max-width: 70%; height: auto; border: 2px solid #ddd; border-radius: 8px; margin-top: 10px; margin-bottom: 20px;">
