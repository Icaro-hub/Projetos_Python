def  soma_total(*numeros):
    total = 0

    for numero in numeros:
        total += numero
    return total

print(soma_total(2,4,6,8))
print(soma_total(31,61,88,8))