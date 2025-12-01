# Conversor Simples de CSV para Markdown

Este projeto é uma aplicação Python simples que converte arquivos CSV em tabelas Markdown. Ele foi criado para facilitar a transformação de dados tabulares em um formato legível e pronto para ser utilizado em documentos Markdown, como README, wikis ou documentação técnica.

## Funcionalidades
- **Conversão automática de CSV para Markdown**: Basta informar o arquivo CSV de entrada e o script gera a tabela Markdown correspondente.
- **Fácil de usar**: Não requer instalação de dependências externas além do Python.
- **Compatível com qualquer CSV**: Suporta arquivos CSV com cabeçalhos e múltiplas linhas de dados.

## Como usar
1. Coloque o arquivo CSV que deseja converter na mesma pasta do script `convert_csv_to_md.py`.
2. Execute o script informando o nome do arquivo CSV:
   ```powershell
   python convert_csv_to_md.py arquivo.csv
   ```
3. O resultado será exibido no terminal ou salvo em um arquivo Markdown, conforme a implementação.

## Exemplo de uso
Suponha que você tenha um arquivo chamado `dados.csv`:
```
Nome,Idade,Cidade
Ana,23,Recife
Bruno,31,Fortaleza
```
Ao executar o script:
```
python convert_csv_to_md.py dados.csv
```
A saída será:
```
| Nome  | Idade | Cidade    |
|-------|-------|-----------|
| Ana   | 23    | Recife    |
| Bruno | 31    | Fortaleza |
```

## Requisitos
- Python 3.x

## Estrutura do Projeto
- `convert_csv_to_md.py`: Script principal responsável pela conversão do CSV para Markdown.

## Utilidade
Este conversor é útil para:
- Desenvolvedores que precisam documentar dados em Markdown.
- Usuários que desejam migrar informações de planilhas para sistemas de documentação.
- Qualquer pessoa que queira transformar rapidamente dados tabulares em Markdown.

## Licença
Este projeto é de uso livre para fins educacionais e pessoais.

---

### Sobre outros arquivos
No momento, o único arquivo presente no projeto é o `convert_csv_to_md.py`, que é responsável por toda a funcionalidade da aplicação. Caso sejam criados outros arquivos no futuro, eles podem servir para:
- Adicionar testes automatizados (ex: `test_convert_csv_to_md.py`).
- Criar uma interface gráfica ou web.
- Adicionar suporte a outros formatos de entrada/saída.
- Documentação adicional ou exemplos de uso.

Se precisar de mais funcionalidades ou arquivos, posso ajudar a criar!
