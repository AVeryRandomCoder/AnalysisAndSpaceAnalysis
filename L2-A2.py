def sum(n):
    return n*(n+1)/2

def arraysum(a):
    sum = 0
    for i in a:
        sum = sum + i
    return sum

def summ(n):
    def prints(n):
        if (n <= 0):
            return n+summ(n-1)

N = int(input("Put a Number"))
A  = [12,3,4,15]
arraysum(A)

