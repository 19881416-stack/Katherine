# Sistema bancario
banco = {}

# Crear cuentas
banco["001"] = {"titular": "Ana", "saldo": 1000, "tipo": "Ahorro"}
banco["002"] = {"titular": "Luis", "saldo": 500, "tipo": "Corriente"}

# Historial de transacciones
historial = []

# Depositar
def depositar(cuenta, cantidad):
    banco[cuenta]["saldo"] += cantidad
    historial.append(("Depósito", cuenta, cantidad))

# Retirar
def retirar(cuenta, cantidad):
    if banco[cuenta]["saldo"] >= cantidad:
        banco[cuenta]["saldo"] -= cantidad
        historial.append(("Retiro", cuenta, cantidad))
    else:
        print("Fondos insuficientes")

# Transferir
def transferir(origen, destino, cantidad):
    if banco[origen]["saldo"] >= cantidad:
        banco[origen]["saldo"] -= cantidad
        banco[destino]["saldo"] += cantidad
        historial.append(("Transferencia", origen, destino, cantidad))
    else:
        print("Fondos insuficientes")

# Ejemplo de operaciones
depositar("001", 200)
retirar("002", 100)
transferir("001", "002", 300)

print(banco)
print(historial)