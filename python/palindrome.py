n=input()
if n==n[ : :-1]:
    print("palindrome")
else:
    print("Not a palindrome")


n=input()
i=0
j=len(n)-1
while(i<=j):
    if n[i]==n[j]:
        i+=1
        j-=1
    else:
        n = False
        break
print("palindrome" if n else "not a palindrome")