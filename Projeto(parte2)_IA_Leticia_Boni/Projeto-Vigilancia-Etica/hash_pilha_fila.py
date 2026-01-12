class TabelaHash:
    def __init__(self, tamanho=5):
        self.tabela = [[] for _ in range(tamanho)]
    
    def hash(self, chave):
        return sum(ord(c) for c in chave) % len(self.tabela)
    
    def inserir(self, chave, valor):
        indice = self.hash(chave)
        self.tabela[indice].append((chave, valor))

    def buscar(self, chave):
        indice = self.hash(chave)
        for k, v in self.tabela[indice]:
            if k == chave:
                return v
        return None

#teste
hash_pacientes = TabelaHash()
hash_pacientes.inserir("Ana","ID001")
hash_pacientes.inserir("Joao","ID002")
hash_pacientes.inserir("Maria","ID003")
hash_pacientes.inserir("Carlos","ID004")
hash_pacientes.inserir("Rita","ID005")

print(hash_pacientes.buscar("Joao"))

#pilha-lifo
pilha = []
pilha.append("alteração1")
pilha.append("alteração2")
print("desfazendo ->", pilha.pop())

#fila-fifo
fila = []
fila.append("Paciente A")
fila.append("Paciente B")
print("atender ->", fila.pop(0))
