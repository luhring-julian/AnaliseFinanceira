#============================================
# Simulador de Análise Financeira V1
# Autor: Julian Luhring
# Projeto desenvolvido para reforçar os conceitos básicos de Python, desenvolvidos durante o Bootcamp de Backend com Python da DIO em parceria com LuizaLabs.
#============================================

print("=== SIMULADOR DE ANÁLISE FINANCEIRA ===")
print("Bem-vindo ao simulador de análise financeira.")
print("Por favor, insira os seguintes dados:\n")

saldo_inicial = float(input("Saldo inicial da conta: R$ "))
valor_entrada = float(input("Valor total de entradas (receitas): R$ "))
valor_saida = float(input("Valor total de saídas (despesas): R$ "))
limite_permitido = float(input("Limite permitido para saldo na conta: R$ "))

saldo_final = saldo_inicial + valor_entrada - valor_saida
movimentacao = valor_entrada + valor_saida

print("\n=== RESUMO NUMÉRICO ===")
print("Saldo inicial.............: R$ ", saldo_inicial)
print("Entradas..................: R$ ", valor_entrada)
print("Saídas....................: R$ ", valor_saida)
print("Saldo final...............: R$ ", saldo_final)
print("Movimentação total........: R$ ", movimentacao)

print("\n=== DIAGNÓSTICO FINANCEIRO (True/False)===")
print("Conta ativa..........................: ", saldo_final is not 0)
print("Saldo saudável.......................: ", (saldo_final >= limite_permitido) and (saldo_final > 0))
print("Fôlego positivo......................: ", saldo_final > 0)
print("Houve movimentação...................: ", not (valor_entrada == 0 and valor_saida == 0))
print("Entrada > Saída......................: ", valor_entrada > valor_saida)
print("Limite ok OU entrada cobre saída.....: ",(saldo_final > limite_permitido) or (valor_entrada >= valor_saida))

print("\nAnálise concluída. Obrigado por utilizar o simulador!")
