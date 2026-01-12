def criptografar(txt, chave=3):
    return "".join(chr(ord(c)+chave) for c in txt)

def descriptografar(txt, chave=3):
    return "".join(chr(ord(c)-chave) for c in txt)

seguro = criptografar("RG12345")
print("Criptografado:", seguro)
print("Original:", descriptografar(seguro))
