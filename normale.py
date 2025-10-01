A = [1] * 10000000
B = [2] * 10000000
C = [0] * 10000000

def somma(inizio, fine):
    for i in range(inizio, fine):
        C[i] = A[i] + B[i]
    return C[0]

somma(0, len(A))
print(C[0])