
import sys
sys.path.insert(0, "src")

from Lab_vetores.vetores import Vector

# Vetores para teste
u = Vector([5, 4])
v = Vector([2, 1])

# Norma e versor
print("Norma:", u.norma())
print("Versor:", u.versor())

# Soma
print("Soma:", u.somar(v))

# Subtração
print("Subtração:", u.subtrair(v))

# Multiplicação por escalar
print("Multiplicação por escalar:", u.multiplicar_escalar(3))

# Produto escalar
print("Produto escalar:", u.produto_escalar(v))
