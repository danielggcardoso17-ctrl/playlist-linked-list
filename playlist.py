# Playlist de músicas usando Linked List
# Cada música é um nó, ligado à próxima música

import json


class No:
    def __init__(self, titulo, artista):
        self.titulo = titulo
        self.artista = artista
        self.proximo = None

class LinkedList:
    def __init__(self):
        self.inicio = None
        self.tocando = None

    def adicionar_no_fim(self, titulo, artista):
        novo = No(titulo, artista)

        if self.inicio is None:
            self.inicio = novo
        else:
            atual = self.inicio
            while atual.proximo is not None:
                atual = atual.proximo
            atual.proximo = novo

    def mostrar(self):
        atual = self.inicio
        while atual is not None:
            print(f"{atual.titulo} - {atual.artista}")
            atual = atual.proximo

    def tocar_proxima(self):
        if self.tocando is None:
            self.tocando = self.inicio
        else:
            self.tocando = self.tocando.proximo

        if self.tocando is None:
            print("Fim da playlist")
        else:
            print(f"Tocando: {self.tocando.titulo} - {self.tocando.artista}")

    def buscar(self, palavra):
        atual = self.inicio
        encontrou = False
        termo = palavra.lower()
        while atual is not None:
            if termo in atual.titulo.lower() or termo in atual.artista.lower():
                print(f"{atual.titulo} - {atual.artista}")
                encontrou = True
            atual = atual.proximo
        if not encontrou:
            print("Nenhuma música encontrada com essa palavra.")

    def remover(self, titulo):
        if self.inicio is None:
            print("Playlist Vazia.")
            return
        if self.inicio.titulo.lower() == titulo.lower():
            self.inicio =  self.inicio.proximo
            print("Música removida.")
            return

        anterior = self.inicio
        atual = self.inicio.proximo


        while atual is not None:
            if atual.titulo.lower() == titulo.lower():
                anterior.proximo = atual.proximo
                print("musica removida")
                return
            
            anterior = atual
            atual = atual.proximo

        print("Música não encontrada.")

    def salvar_playlist(self):
        musicas = []
        atual = self.inicio
        while atual:
            musicas.append({
                "titulo": atual.titulo,
                "artista": atual.artista
            })
            atual = atual.proximo
        with open("playlist.json", "w") as f:
            json.dump(musicas, f, ensure_ascii=False, indent=4)
            
    def carregar_playlist(self):
        try:
            with open("playlist.json", "r") as f:
                musicas = json.load(f)
                for musica in musicas:
                    self.adicionar_no_fim(musica["titulo"], musica["artista"])
        except FileNotFoundError:
            pass

playlist = LinkedList()
playlist.carregar_playlist()

while True:
    print("\n1 - Adicionar música")
    print("2 - Mostrar playlist")
    print("3 - Tocar próxima")
    print("4 - Buscar música")
    print("5 - Remover música")
    print("6 - Sair")
    opcao = input("Escolha: ")

    if opcao == "1":
        titulo = input("Título: ")
        artista = input("Artista: ")
        playlist.adicionar_no_fim(titulo, artista)
        playlist.salvar_playlist()
    elif opcao == "2":
        playlist.mostrar()
    elif opcao == "3":
        playlist.tocar_proxima()
    elif opcao == "4":
        palavra = input("Digite a palavra a ser buscada: ")
        playlist.buscar(palavra)
    elif opcao == "5":
        titulo = input("Digite o título da música a ser removida: ")
        playlist.remover(titulo)
        playlist.salvar_playlist()
    elif opcao == "6":
        break
    else:
        print("Opção inválida, tente novamente.")