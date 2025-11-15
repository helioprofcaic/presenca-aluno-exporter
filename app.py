from flask import Flask, jsonify, render_template, send_from_directory
import pandas as pd
import os
import json
from pathlib import Path
import logging
import markdown # Importar a biblioteca markdown
import re # Importar para extrair o título
from pathlib import Path

# Inicializa a aplicação Flask
app = Flask(__name__)

# Configura o logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# Obtém o diretório onde o script app.py está localizado
SCRIPT_DIR = Path(__file__).resolve().parent
# Sobe um nível para a raiz do projeto
PROJECT_ROOT = SCRIPT_DIR.parent

# Define os caminhos relativos à raiz do projeto
ALUNOS_CSV_PATH = PROJECT_ROOT / "presenca-aluno" / "alunos.csv"
TURMAS_JSON_PATH = PROJECT_ROOT / "presenca-aluno" / "data" / "turmas-com-disciplinas.json"
QRCodes_DIR = PROJECT_ROOT / "qrcodes"

# --- Verificações pré-execução para os arquivos de dados ---
if not ALUNOS_CSV_PATH.is_file():
    logger.critical(f"CRÍTICO: Arquivo CSV de alunos não encontrado em {ALUNOS_CSV_PATH}")
    # Sai ou levanta uma exceção para impedir que a aplicação inicie
    raise FileNotFoundError(f"Arquivo CSV de alunos não encontrado em {ALUNOS_CSV_PATH}")

if not TURMAS_JSON_PATH.is_file():
    logger.critical(f"CRÍTICO: Arquivo JSON de turmas não encontrado em {TURMAS_JSON_PATH}")
    raise FileNotFoundError(f"Arquivo JSON de turmas não encontrado em {TURMAS_JSON_PATH}")

# --- Fim das verificações pré-execução ---



def load_alunos_data(csv_path):
    """Carrega os dados dos alunos do arquivo CSV e retorna uma lista de registros."""
    try:
        # Removeu usecols para ler todas as colunas, para maior robustez.
        df_alunos = pd.read_csv(csv_path, encoding='utf-8', dtype={'codigo_turma': str})
        # Seleciona apenas as colunas que precisamos após o carregamento.
        df_alunos = df_alunos[['id_aluno', 'nome', 'codigo_turma']]
        df_alunos['id_aluno'] = df_alunos['id_aluno'].astype(str)
        df_alunos.fillna('N/A', inplace=True)
        alunos_data = df_alunos.to_dict(orient='records')
        logger.info(f"Carregados {len(alunos_data)} registros de alunos de {csv_path}")  # Loga o número de registros carregados

        return alunos_data
    except FileNotFoundError:
        logger.error(f"Arquivo CSV não encontrado: {csv_path}")
        return None
    except pd.errors.EmptyDataError:
        logger.error(f"O arquivo CSV está vazio: {csv_path}")
        return None
    except pd.errors.ParserError:
        logger.error(f"Erro ao analisar o arquivo CSV: {csv_path}")
        return None
    except KeyError as e:
        logger.error(f"Coluna esperada ausente no CSV: {e}")
        return None
    except Exception as e:
        logger.exception(f"Erro ao carregar dados dos alunos de {csv_path}: {e}")
        return None


def load_turmas_data(json_path):
    """Carrega os dados das turmas do arquivo JSON e retorna um dicionário."""
    turmas_data = {}
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            class_list = json.load(f)
            for class_info in class_list:
                codigo_turma = class_info.get('codigoTurma')
                # Garante que a chave seja uma string para corresponder ao 'codigo_turma' do CSV
                if codigo_turma:
                    codigo_turma = str(codigo_turma)

                nome_turma = class_info.get('nomeTurma', 'N/A')
                disciplinas = []
                for disciplina in class_info.get('disciplinas', []):
                    disciplinas.append(disciplina.get('nomeDisciplina', 'N/A'))

                if codigo_turma:
                    turmas_data[codigo_turma] = {
                        'nomeTurma': nome_turma,
                        'disciplinas': disciplinas
                    }
        logger.info(f"Carregados {len(turmas_data)} registros de turmas de {json_path}")
        return turmas_data
    except FileNotFoundError:
        logger.error(f"Arquivo JSON não encontrado: {json_path}")
        return {}
    except json.JSONDecodeError:
        logger.error(f"Erro ao decodificar o arquivo JSON: {json_path}")
        return {}
    except Exception as e:
        logger.exception(f"Erro ao carregar dados das turmas de {json_path}: {e}")
        return {}

# Carrega os dados na inicialização da aplicação
alunos_data = load_alunos_data(ALUNOS_CSV_PATH)
turmas_data = load_turmas_data(TURMAS_JSON_PATH)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    """Endpoint da API para recuperar dados dos alunos, agrupados por turma."""
    # Se houver um erro ao carregar os dados, retorna uma resposta de erro
    if alunos_data is None:
        logger.error("A chamada à API falhou porque alunos_data é None.")
        return jsonify({"error": "Falha ao carregar dados dos alunos (alunos_data é None)."}), 500
    if not turmas_data:
        logger.error("A chamada à API falhou porque turmas_data está vazio.")
        return jsonify({"error": "Falha ao carregar dados das turmas (turmas_data está vazio)."}), 500

    turmas_agrupadas = {}

    # Primeiro, inicializa as turmas a partir de turmas_data para garantir que todas as turmas apareçam
    for codigo, info in turmas_data.items():
        turmas_agrupadas[codigo] = {
            "codigo_turma": codigo,
            "nome_turma": info.get('nomeTurma', 'N/A'),
            "disciplinas": info.get('disciplinas', []),
            "alunos": []
        }

    # Agora, processe e adicione os alunos
    for student in alunos_data:
        codigo_turma = student.get('codigo_turma')
        if codigo_turma in turmas_agrupadas:
            # Processa apenas os dados específicos do aluno
            student_info = {
                'nome': student.get('nome'),
                'ra': str(student['id_aluno']),
            }
            qr_code_filename = f"turma_{codigo_turma}_ra_{student['id_aluno']}.png"
            qr_code_path = QRCodes_DIR / qr_code_filename
            student_info['qr_code_url'] = f'/qrcodes/{qr_code_filename}' if qr_code_path.exists() else None

            turmas_agrupadas[codigo_turma]['alunos'].append(student_info)

    # Converte o dicionário de turmas em uma lista para a resposta JSON
    lista_de_turmas = list(turmas_agrupadas.values())

    return jsonify(lista_de_turmas)


@app.route('/qrcodes/<filename>')
def serve_qrcode(filename):
    """Serve as imagens de QR code do diretório especificado."""
    # Valida o nome do arquivo para prevenir travessia de diretório
    filename = os.path.basename(filename)
    return send_from_directory(QRCodes_DIR, filename)

@app.route('/print')
def print_page():
    """Renderiza a página de impressão de QR codes."""
    return render_template('print.html')


# Certifique-se de que SCRIPT_DIR esteja definido (ex: SCRIPT_DIR = Path(__file__).parent)

@app.route('/docs/<path:filename>')
def serve_doc(filename):
    """Renderiza um arquivo Markdown como HTML."""
    docs_dir = SCRIPT_DIR / 'docs'
    filepath = docs_dir / filename

    if not filepath.is_file():
        return "Documento não encontrado", 404

    with open(filepath, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # CORREÇÃO CHAVE: Ativar a extensão 'extra' para suportar Tabelas e outros recursos.
    html_content = markdown.markdown(md_content, extensions=['extra'])
    
    # Extrai o título do primeiro H1 ou usa o nome do arquivo
    title_match = re.search(r'^#\s*(.*)', md_content, re.MULTILINE)
    title = title_match.group(1) if title_match else filename.replace('.md', '').replace('-', ' ').title()

    # Reescreve os caminhos das imagens para usar a rota de assets
    # NOTA: O re.sub que você está usando parece estar CORRETO para o seu setup de assets.
    html_content = re.sub(r'<img src="assets/(.*?)"', r'<img src="/docs/assets/\1"', html_content)

    return render_template('doc_template.html', content=html_content, title=title)


@app.route('/docs/assets/<path:filename>')
def serve_doc_assets(filename):
    """Serve os arquivos de assets para os documentos Markdown."""
    assets_dir = SCRIPT_DIR / 'docs' / 'assets'
    return send_from_directory(assets_dir, filename)


if __name__ == '__main__':
    app.run(debug=True)