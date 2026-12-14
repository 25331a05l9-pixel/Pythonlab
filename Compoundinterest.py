p = float(input("Enter principal amount: "))
t = float(input("Enter time: "))
r = float(input("Enter rate of interest: "))

ci = p * (1 + r/100)**t - p

print("Compound Interest =", ci)
