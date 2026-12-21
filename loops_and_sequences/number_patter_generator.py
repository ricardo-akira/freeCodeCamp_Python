def number_pattern(n):
    if not isinstance(n ,int):
        return 'Argument must be an integer value.'
    elif n < 1:
        return 'Argument must be an integer greater than 0.'
    numeros = []
    for num in range(1, n + 1):
        numeros.append(str(num))
    numeros = " ".join(numeros)
    return numeros

print(number_pattern(4))
