def primeNumber(n):
    if n<=1:
        return "Not a prime number"
    for i in range(2,n):
        if n%i==0:
            return "Not a prime number"
    return "prime Number"
n=int(input())
print(primeNumber(n))
    