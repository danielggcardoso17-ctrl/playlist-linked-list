# Playlist de músicas usando Linked List
# Cada música é um nó, ligado à próxima música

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


playlist = LinkedList()

while True:
    print("\n1 - Adicionar música")
    print("2 - Mostrar playlist")
    print("3 - Tocar próxima")
    print("4 - Sair")
    opcao = input("Escolha: ")

    if opcao == "1":
        titulo = input("Título: ")
        artista = input("Artista: ")
        playlist.adicionar_no_fim(titulo, artista)
    elif opcao == "2":
        playlist.mostrar()
    elif opcao == "3":
        playlist.tocar_proxima()
    elif opcao == "4":
        break