import threading as t

A = [1] * 10000000
B = [2] * 10000000
C = [0] * 10000000

def somma(inizio, fine):
    for i in range(inizio, fine):
        C[i] = A[i] + B[i]
    return C[0]

blocchi = len(A)//4
threads = []

for i in range(4):
    inizio = i * blocchi
    fine = (i + 1) * blocchi
    thread = t.Thread(target=somma, args=(inizio,fine))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print(C[0])