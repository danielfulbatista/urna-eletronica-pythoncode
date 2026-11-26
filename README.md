# Urna Eletrônica Simulada (Python)

Projeto didático de votação em terminal, feito para o Projeto Integrador. **Não é uma urna real e não possui segurança eleitoral.**

## O que o sistema faz
- 2 candidatos a prefeito e 5 candidatos a vereador (nomes e partidos fictícios).
- Exibe uma zerésima ou inicia a votação.
- Permite voto em candidato, branco (digitar 0) e nulo (número inexistente, confirmado pelo eleitor).
- Mostra nome e partido para números válidos.
- Confirma cada voto; se não confirmar, permite refazer.
- Ao final de cada eleitor, permite continuar para outro ou encerrar.
- Apura os votos e mostra prefeito vencedor; empate para prefeito informa segundo turno.
- Mostra até 3 vereadores mais votados, apenas entre os que receberam voto. Se houver empate na terceira posição, mostra todos os empatados.

## Como executar (Windows)
1. Instale Python 3 se ainda não estiver instalado: https://www.python.org/downloads/
2. Durante instalação, marque **Add Python to PATH**.
3. Extraia o ZIP para uma pasta.
4. Dê dois cliques em `executar_urna.bat`. Se não funcionar, abra o terminal nessa pasta e execute `python urna.py`.
5. Siga as opções e digite os números quando o sistema pedir.

## Alterar nomes e partidos
Abra `urna.py` com Bloco de Notas ou VS Code. No começo do arquivo, altere os dados em `CANDIDATOS_PREFEITO` e `CANDIDATOS_VEREADOR`. Preserve os números entre aspas e a estrutura dos dados.

## GitHub (publicar o código)
1. Crie/entre na sua conta em https://github.com/
2. Clique no `+` no canto superior e escolha **New repository**.
3. Nome sugerido: `urna-eletronica-python`.
4. Deixe Public (se quiser que professor possa ver) e clique **Create repository**.
5. Na página do repositório, escolha **Add file > Upload files**.
6. Extraia o ZIP no computador e arraste os arquivos (urna.py, README.md, executar_urna.bat) para a área de upload.
7. Clique **Commit changes**.
8. Copie o endereço do repositório e coloque no trabalho, se for solicitado.

## Arquivos
- `urna.py`: código-fonte do programa.
- `executar_urna.bat`: atalho de execução no Windows.
- `README.md`: explicações e instruções.
