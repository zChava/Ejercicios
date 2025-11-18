def pi_leibniz(N):
    suma = 0.0
    for n in range(N+1):
        suma += ((-1)**n)/(2*n+1)
    return 4 * suma

print(pi_leibniz(1000000))
