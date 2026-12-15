# Playlist com Linked List

Uma playlist de músicas em Python, feita no terminal, usando uma Linked List (lista encadeada) por trás.

## O que o projeto faz

- Adicionar músicas (título e artista) no fim da playlist
- Mostrar todas as músicas na ordem
- Tocar a próxima música, uma por uma
- Menu no terminal para escolher o que fazer
- Buscar música por título ou artista
- Remover música pelo título
- Salvar as músicas em `playlist.json` e carregar ao abrir o programa

## Como rodar

```bash
python playlist.py
```

Depois é só escolher uma opção no menu:

```
1 - Adicionar música

2 - Mostrar playlist

3 - Tocar próxima

4 - Buscar música

5 - Remover música

6 - Sair
```

## Salvamento em JSON

As músicas ficam salvas no arquivo `playlist.json` e são carregadas automaticamente quando o programa abre, então a playlist não se perde ao sair.

- Ao adicionar ou remover uma música, a playlist é salva no arquivo.
- Ao abrir o programa, as músicas salvas são carregadas de volta, na mesma ordem.
- Se o arquivo ainda não existir, como na primeira vez que o programa roda, a playlist começa vazia, sem erro.

O arquivo guarda uma lista de músicas, cada uma com título e artista:

```json
[
    {
        "titulo": "Imagine",
        "artista": "John Lennon"
    },
    {
        "titulo": "Black",
        "artista": "Pearl Jam"
    }
]
```

## Por que Linked List?

Cada música é um nó, que guarda o título, o artista e o endereço da próxima música. É como uma caça ao tesouro: cada nó aponta para o próximo.

- **Array (list do Python):** ótimo para acessar um elemento direto pelo índice, em tempo constante O(1). Ruim para inserir no início/meio, porque precisa empurrar todo mundo.
- **Linked List:** ótima para inserir no início e para andar em sequência, como uma playlist. Ruim para acessar um índice direto, porque precisa andar um por um do início até lá, em tempo linear O(n).

## O que eu aprendi

- O que é um nó: dado + endereço do próximo nó
- Como adicionar no fim de uma Linked List
- Como andar pela lista para mostrar e tocar as músicas
- A diferença prática entre Array e Linked List
- Como salvar e carregar dados em JSON com `json.dump` e `json.load`
- Como tratar arquivo que ainda não existe com `try` / `except`
- Como usar `.gitignore` para deixar arquivo gerado fora do GitHub

Projeto feito durante o curso "Learn Data Structures and Algorithms Visually", do freeCodeCamp, com o Sumit Saha.

