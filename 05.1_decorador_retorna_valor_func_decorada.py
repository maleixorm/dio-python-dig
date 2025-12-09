def meu_decorador(funcao):
    def envelope(*args, **kwargs):
        print("faz algo antes de executar")
        resultado = funcao(*args, **kwargs)
        print("faz algo depois de executar")
        return resultado
    
    return envelope


@meu_decorador
def ola_mundo(nome, nota):
    print(f"Olá {nome}! Sua nota é {nota}!")
    return nome.upper()

resultado = ola_mundo("João", 1000)
print(resultado)