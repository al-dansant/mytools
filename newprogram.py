import MYTOOLS

n = int(input("Digite um número entre 0 e 100: "))
print(f"Pi com {n} casas decimais:\n{MYTOOLS.pi_real(n)}")
print(f"O número de Euler com {n} casas decimais:\n{MYTOOLS.e_real(n)}")
