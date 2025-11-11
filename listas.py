# Programa que indica se uma pessoa é "Suspeita", "Assassina" ou "Inocente" através de perguntas feitas
import sys
import os
os.system('cls')

programa = 1

while programa == 1 :

    perguntas = ["Você telefonou para a vítima antes do ocorrido? ", "Você esteve no local do crime? ", "Você mora perto da vítima? ", "Você devia para a vítima? ", "Você já trabalhou com a vítima? "]

    print('Atenção! Você será interrogado para sabermos se há participação no crime \nResponda apenas com "s" ou "n"')

    print(10 * "")

    respostas = []
    for pergunta in perguntas:
        resposta = input(pergunta + "(s/n): ").lower()
        respostas.append(resposta)

    positivas = respostas.count("s")

    if positivas == 5:
        classificacao = "Assassino"

    elif 3 <= positivas <= 4:
        classificacao = "Cúmplice"

    elif positivas == 2:
        classificacao = "Suspeito"

    else:
        classificacao = "Inocente"


    print("Você foi classificado como: ", classificacao)
    print(30 * " ")

    # FINALIZAÇÃO
    continuar = int(input("Deseja reiniciar o programa? \n[1] Reinicia o programa \n[2] Finaliza o programa \n"))
    if continuar == 2 :
        programa = 0
    elif continuar == 1 :
        os.system('cls')

print(55 * "-")
print(10 * "")

print("Programa realizado pela aluna Graziella Oliveira Martins do curso técnico de Desenvolvimento de Sistema do 3º módulo")

print(10 * "")
print(55 * "-")

print(2 * "")
input("Aperte 'Enter' para finalizar")
