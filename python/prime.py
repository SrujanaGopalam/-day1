n=int(input())
n = True
for i in range(2,n):
    if n%i==0:
        n = False
        print("is a prime")
else:
    print("is not a prime")