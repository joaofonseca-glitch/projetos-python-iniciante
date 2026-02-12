import time

t = input("Digite o tempo (em segundos): ")

if t.isdigit():
    t = int(t)
else:
    print("Você não digitou um número.")
    quit()

while t:
    minuto, segundo = divmod(t,60)
    timer = "{:02d}:{:02d}".format(minuto, segundo)
    print(timer,end="\r")
    time.sleep(1)
    t = t - 1

print("TEMPO ACABOU !!!")

