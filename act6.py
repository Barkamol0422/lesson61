def hanoi(n,a,b,c):
    if n==1:
        print("Move 1 rod from",a,"to rod",b)
        return
    hanoi(n-1,a,c,b)
    print(f"Move {n} rod from {a} to rod {b}")
    hanoi(n-1,c,b,a)
n=int(input("Enter a number of disks that you can move: "))
hanoi(n,"A", "B", "C")
