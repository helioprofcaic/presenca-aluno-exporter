document.addEventListener('DOMContentLoaded', () => {
    const turmaFilter = document.getElementById('turma-filter');
    const raFilter = document.getElementById('ra-filter');
    const printButton = document.getElementById('print-button');
    const qrCodeGrid = document.getElementById('qr-code-grid');
    
    let allData = [];

    // Busca os dados e popula a visualização inicial
    fetch('/api/data')
        .then(response => response.json())
        .then(turmas => {
            allData = turmas;
            populateTurmaFilter(turmas);
            renderQRCodes();
        })
        .catch(error => {
            console.error('Erro ao carregar dados:', error);
            qrCodeGrid.innerHTML = '<p class="no-data">Erro ao carregar os dados.</p>';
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

    // Renderiza os QR codes com base nos filtros atuais
    function renderQRCodes() {
        const selectedTurma = turmaFilter.value;
        const searchRA = raFilter.value.trim();
        qrCodeGrid.innerHTML = '';

        let hasResults = false;

        allData.forEach(turma => {
            if (selectedTurma === 'all' || turma.codigo_turma === selectedTurma) {
                
                const filteredAlunos = turma.alunos.filter(aluno => {
                    return !searchRA || aluno.ra.includes(searchRA);
                });

                if (filteredAlunos.length > 0) {
                    hasResults = true;
                    filteredAlunos.forEach(aluno => {
                        const qrCard = document.createElement('div');
                        qrCard.classList.add('qr-card');

                        const qrCodeUrl = aluno.qr_code_url || 'https://via.placeholder.com/180?text=QR+Indisponível';
                        
                        // O RA não é exibido, conforme os requisitos
                        qrCard.innerHTML = `
                            <img src="${qrCodeUrl}" alt="QR Code de ${aluno.nome}">
                            <p>${aluno.nome || 'Nome não informado'}</p>
                        `;
                        qrCodeGrid.appendChild(qrCard);
                    });
                }
            }
        });

        if (!hasResults) {
            qrCodeGrid.innerHTML = '<p class="no-data">Nenhum resultado encontrado para os filtros aplicados.</p>';
        }
    }

    // Adiciona os ouvintes de eventos
    turmaFilter.addEventListener('change', renderQRCodes);
    raFilter.addEventListener('input', renderQRCodes);
    printButton.addEventListener('click', () => {
        window.print();
    });
});