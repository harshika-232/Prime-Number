def primeNumber(n):
    if n<=1:
        return"Not a prime Number"
    for i in range(2,n):
        if n%i==0:
            return"Not a prime number"
    return"Prime number"        
n=int(input("Enter a prime number :"))
print(primeNumber(n))