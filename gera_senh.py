import random
import string

def gerador_senha(tam_senh = 8):
    letra_opcoes = string.ascii_letters
    num_opcoes = string.digits
    pont_opcoes = string.punctuation
    opcoes = letra_opcoes + num_opcoes + pont_opcoes

    senha_usuario =""

    for i in range(0, tam_senh):
        digito = random.choice(opcoes)
        senha_usuario = senha_usuario + digito

    return senha_usuario

tam_senh_usiario = input("Digite o tamahno da senha: ")

if tam_senh_usiario.isdigit():
    tam_senh_usiario = int(tam_senh_usiario)
else:
    print("Não digitou número")
    quit()

resposta = gerador_senha(tam_senh = tam_senh_usiario)
print(f"A senha gerada foi: \n {resposta}")