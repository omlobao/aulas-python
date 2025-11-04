conta_normal = True
saldo = 2000
saque = 2500
cheque_especial = 450
conta_universitaria = False

if conta_normal:
    if saldo >= saque:
        print("Saque realizado com sucesso!.")
    elif saque <= (saldo + cheque_especial):
        print("saque realizado com sucesso do cheque especial")
    else:
        print("nao foi possivel realizar o saque")
elif conta_universitaria:
    if saldo >= saque:
        print("saque realizado com sucesso")
    else:
        print("saldo insuficiente")
else:
    print("O sistema nao reconhece o seu tipo de conta.")