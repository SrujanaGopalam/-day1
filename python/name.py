a=input()
if a[0]==a[len(a)-1]:
    print("Lucky")
else:
    print("Super Lucky")


token=int(input())
brand=input()
if token==10:
    print("collect chips")
elif token==20:
    if brand=="m":
        print("collect mazza")
    elif brand=="s":
        print("collect sprite")
    elif brand=="w":
        print("collect water bottle")
    elif brand=="c":
        print("collect coke")
    else:
        print("invalid brand")
else:
    print("invalid token")
        
