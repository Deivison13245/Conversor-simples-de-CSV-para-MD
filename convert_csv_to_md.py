import argparse
import csv
import os
import sys
from typing import List, Optional

# --- Funções Auxiliares de Formatação ---

def escape_cell(cell: str) -> str:
    """Escapa caracteres especiais do Markdown dentro da célula (pipe e backtick)."""
    if cell is None:
        return ""
    # Escapa pipe e backtick
    cell = cell.replace('|', '\\|')
    cell = cell.replace('`', '\\`')
    return cell


def normalize_multiline(cell: str, strategy: str) -> str:
    """Normaliza quebras de linha em células (IMPORTANTE para evitar quebras de linha no arquivo MD)."""
    if cell is None:
        return ""
    
    # Esta é a chave da correção: o replace de \n deve acontecer aqui.
    if strategy == 'br':
        # Substitui a quebra de linha por <br> (tag HTML para quebra de linha)
        return cell.replace('\n', '<br>')
    if strategy == 'space':
        # Substitui a quebra de linha por um espaço
        return cell.replace('\n', ' ')
    
    # default: 'keep' - mantém a quebra de linha original, mas a tabela MD será quebrada visualmente.
    return cell


def format_md_row(row: List[str], multiline_strategy: str) -> str:
    """Formata uma lista de strings em uma linha de tabela Markdown (sem quebras de linha intermediárias)."""
    cells = []
    for c in row:
        # 1. Normaliza as multilines (CORREÇÃO: substitui \n por <br> ou espaço)
        c = normalize_multiline(c, multiline_strategy)
        # 2. Escapa caracteres especiais
        c = escape_cell(c)
        # 3. Adiciona bordas e remove espaços extras do conteúdo
        cells.append(f' {c.strip()} ')
        
    # Retorna a linha formatada, seguida da quebra de linha DO ARQUIVO (\n)
    return '|' + '|'.join(cells) + '|\n'


def get_md_separator(width: int, align_list: List[str]) -> str:
    """Gera a linha de separação da tabela Markdown com base no alinhamento."""
    separators = []
    
    align_map = {
        'left': '---',
        'center': ':---:',
        'right': '---:'
    }

    # Repete a lista de alinhamento se for menor que a largura da tabela
    full_align_list = (align_list * (width // len(align_list) + 1))[:width]
    
    for align_key in full_align_list:
        # O separador padrão é '---' (que geralmente alinha à esquerda)
        separator = align_map.get(align_key.lower(), '---')
        separators.append(f' {separator.strip()} ')

    return '|' + '|'.join(separators) + '|\n'


# --- Função Principal de Conversão ---

def csv_to_md(input_path: str, output_path: str, delimiter: str = ',', has_header: bool = True,
              encoding: str = 'utf-8', multiline: str = 'br', align: str = 'left') -> None:
    """Converte o arquivo CSV em um arquivo Markdown (.md)."""
    # Validação básica do delimitador
    if delimiter is None or len(delimiter) != 1:
        raise ValueError("O delimitador deve ser um único caractere")
    
    # 1. Leitura do CSV
    try:
        with open(input_path, newline='', encoding=encoding) as csvfile:
            reader = csv.reader(csvfile, delimiter=delimiter)
            rows = list(reader)
    except FileNotFoundError:
        raise FileNotFoundError(f"Arquivo CSV não encontrado: {input_path}")
    except UnicodeDecodeError as e:
        raise ValueError(f"Erro de codificação. Tente especificar um encoding diferente de '{encoding}': {e}") from e
    
    if not rows:
        with open(output_path, 'w', encoding='utf-8') as outf:
            outf.write('')
        return

    # 2. Determinação do Cabeçalho e Dados
    if has_header:
        header = rows[0]
        data_rows = rows[1:]
    else:
        max_cols = max(len(r) for r in rows)
        header = [f'col{i+1}' for i in range(max_cols)]
        data_rows = rows

    width = len(header)
    
    # 3. Normalização das Linhas de Dados (ajuste de largura)
    normalized_data_rows = []
    for r in data_rows:
        row = list(r) + [''] * (width - len(r)) if len(r) < width else r[:width]
        normalized_data_rows.append(row)

    # 4. Processamento do Alinhamento
    align_list = [a.strip() for a in align.split(',')]

    # 5. Construção e Escrita do Markdown
    try:
        with open(output_path, 'w', encoding='utf-8') as outf:
            # Cabeçalho
            outf.write(format_md_row(header, multiline))
            
            # Separador (com alinhamento)
            outf.write(get_md_separator(width, align_list))
            
            # Linhas de dados
            for r in normalized_data_rows:
                outf.write(format_md_row(r, multiline))
    except Exception as e:
        raise RuntimeError(f"Falha ao escrever arquivo de saída: {e}") from e


# --- Função Principal da CLI ---

def main(argv: Optional[List[str]] = None):
    """Função principal para execução via linha de comando."""
    parser = argparse.ArgumentParser(description='Converter CSV para tabela Markdown (.md)')
    parser.add_argument('--input', '-i', required=True, help='Caminho do arquivo CSV de entrada')
    parser.add_argument('--output', '-o', required=False, help='Caminho do arquivo Markdown de saída (default: mesma pasta, .md)')
    parser.add_argument('--delimiter', '-d', default=',', help='Delimitador do CSV (padrão: ,)')
    parser.add_argument('--no-header', dest='header', action='store_false', help='Indica que o CSV não tem cabeçalho')
    parser.add_argument('--encoding', default='utf-8', help='Encoding do arquivo CSV (padrão: utf-8)')
    parser.add_argument('--multiline', choices=['br','space','keep'], default='br', help='Como tratar quebras de linha em células: br (default: <br>), space, keep')
    parser.add_argument('--align', default='left', help='Alinhamento das colunas (padrão: left). Use uma lista separada por vírgulas para alinhar colunas específicas. Ex: "left,center,right"')

    args = parser.parse_args(argv)

    input_path = args.input
    if not args.output:
        base, _ = os.path.splitext(input_path)
        output_path = base + '.md'
    else:
        output_path = args.output

    try:
        csv_to_md(
            input_path, 
            output_path, 
            delimiter=args.delimiter, 
            has_header=args.header,
            encoding=args.encoding, 
            multiline=args.multiline,
            align=args.align
        )
        print(f"Sucesso! Arquivo Markdown gerado em: {output_path}")
    except Exception as e:
        print(f'\n[ERRO] Falha na conversão: {e}', file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()