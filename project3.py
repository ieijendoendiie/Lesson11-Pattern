r = int(input("Enter the number of rows: "))
if r%2==0:
    hdr = int(r/2)
else:
    hdr = int(r/2)+1
sp = hdr-1
for i in range(1, hdr+1):
    for j in range(1, sp+1):
        print(end=" ")
    sp -=1
    num =1
    for j in range(2*i-1):
        print(end=str(num))
        num +=1
    print()
sp = 1
for i in range(1, hdr):
        for j in range(1, sp+1):
            print(end=" ")
        sp +=1
        num = 1
        for j in range(1, 2*(hdr-i)):
            print(end=str(num))
            num +=1
        print()