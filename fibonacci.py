# fibonacci series upto n terms
fib = lambda n:n if n <=1 else fib(n-1) + fib(n-2)


n=int(input("enter how many numbers you want: "))
series = [fib(i) for i in range(n)]
print(series)