document.addEventListener('DOMContentLoaded', () => {
    const turmaFilter = document.getElementById('turma-filter');
    const searchFilter = document.getElementById('search-filter');
    const reportContainer = document.getElementById('report-container');
    
    let allData = [];

    // Busca os dados e popula a visualização inicial
    fetch('/api/data')
        .then(response => {
            if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
            return response.json();
        })
        .then(turmas => {
            allData = turmas;
            populateTurmaFilter(turmas);
            renderReport();
        })
        .catch(error => {
            console.error('Erro ao carregar dados:', error);
            reportContainer.innerHTML = '<p class="no-data">Erro ao carregar os dados. Verifique o console para mais detalhes.</p>';
        });

    // Popula o menu suspenso de filtro de turma
    function populateTurmaFilter(turmas) {
        turmas.forEach(turma => {
            const option = document.createElement('option');
            option.value = turma.codigo_turma;
            option.textContent = turma.nome_turma;
            turmaFilter.appendChild(option);
        });
    }

    // Renderiza o relatório com base nos filtros atuais
    function renderReport() {
        const selectedTurma = turmaFilter.value;
        const searchTerm = searchFilter.value.trim().toLowerCase();
        reportContainer.innerHTML = '';

        let hasResults = false;

        allData.forEach(turma => {
            // Filtra pela turma selecionada
            if (selectedTurma !== 'all' && turma.codigo_turma !== selectedTurma) {
                return;
            }

            // Filtra os alunos pelo termo de busca
            const filteredAlunos = turma.alunos.filter(aluno => {
                const nameMatch = aluno.nome ? aluno.nome.toLowerCase().includes(searchTerm) : false;
                const raMatch = aluno.ra ? aluno.ra.includes(searchTerm) : false;
                return !searchTerm || nameMatch || raMatch;
            });

            // Renderiza o contêiner da turma apenas se houver alunos correspondentes
            if (filteredAlunos.length > 0) {
                hasResults = true;
                const turmaDiv = document.createElement('div');
                turmaDiv.classList.add('turma-container');

                const disciplinasStr = turma.disciplinas.join(', ') || 'Nenhuma';
                
                const turmaHeader = document.createElement('div');
                turmaHeader.classList.add('turma-header');
                turmaHeader.innerHTML = `
                    <h2 class="turma-title">${turma.nome_turma}</h2>
                    <p class="turma-disciplinas"><strong>Disciplinas:</strong> ${disciplinasStr}</p>
                `;
                turmaDiv.appendChild(turmaHeader);

                const studentListDiv = document.createElement('div');
                studentListDiv.classList.add('student-list-inner');

                filteredAlunos.forEach(student => {
                    const studentCard = document.createElement('div');
                    studentCard.classList.add('student-card');
                    const qrCodeUrl = student.qr_code_url || 'https://via.placeholder.com/80?text=N/A';
                    studentCard.innerHTML = `
                        <img src="${qrCodeUrl}" alt="QR Code de ${student.nome}">
                        <div class="student-info">
                            <p><strong>Nome:</strong> ${student.nome || 'Não informado'}</p>
                            <p><strong>RA:</strong> ${student.ra || 'Não informado'}</p>
                        </div>
                    `;
                    studentListDiv.appendChild(studentCard);
                });
                
                turmaDiv.appendChild(studentListDiv);
                reportContainer.appendChild(turmaDiv);
            }
        });

        if (!hasResults) {
            reportContainer.innerHTML = '<p class="no-data">Nenhum resultado encontrado para os filtros aplicados.</p>';
        }
    }
    
    // Adiciona os ouvintes de eventos
    turmaFilter.addEventListener('change', renderReport);
    searchFilter.addEventListener('input', renderReport);
});