import random

class Perceptron:
    def __init__(self, lr=0.1, epocas=20):
        self.lr = lr
        self.epocas = epocas
        self.w = [random.random(), random.random()]
        self.bias = random.random()

    def ativacao(self, x):
        return 1 if x >= 0 else 0
    
    def prever(self, x1, x2):
        return self.ativacao(x1*self.w[0] + x2*self.w[1] + self.bias)
    
    def treinar(self, dados, saidas):
        for _ in range(self.epocas):
            for i in range(len(dados)):
                x1, x2 = dados[i]
                y = self.prever(x1, x2)
                erro = saidas[i] - y
                self.w[0] += erro * x1 * self.lr
                self.w[1] += erro * x2 * self.lr
                self.bias += erro * self.lr

#portaadn-treinando
entradas = [(0,0),(0,1),(1,0),(1,1)]
saidas   = [0,0,0,1]

p = Perceptron()
p.treinar(entradas, saidas)

for e in entradas:
    print(e, "->", p.prever(e[0],e[1]))
