import factor_module
n=int(input("Enter a number: "))
f=factor_module.fact(n)
pf=factor_module.prime_fact(n)
print("Factors:",f)
print("Prime Factors:",pf)