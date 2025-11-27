class ContaBancaria():
    def __init__(self, nome_titular, saldo_inicial=0):
        self._titular = nome_titular
        self._saldo = saldo_inicial

        @property
        def titular(self):
            return self._titular
        
        def ver_saldo(self):
            return self._saldo
        
        def depositar(self, valor):
            if valor > 0:
                self._saldo += valor
                valor = input("Bem vindo, digite o valor que deseja depositar: ")
                print(f"Depósito de valor {valor} concluido com sucesso!")
            else:
                print("Valor de depósito inválido!")

        def sacar(self, valor):
            if valor <= 0:
                print("Valor de saque inválido!")
            elif valor > self._saldo:
                print("Saldo insuficiente!")
            else:
                self._saldo -= valor
                print(f"Saque de valor R${valor} realizado!")
        
conta = ContaBancaria("Lane", 100)

print(conta.ver_saldo())
conta.depositar(50)
conta.sacar(27)
print(conta.ver_saldo())

        