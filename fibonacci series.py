def sum1(n,s=0):
    if n==0:
        return 0
    else:
        rem=n%10
        s=s+rem
        return s+sum1(int(n/10))
n=int(input("Enter a number:"))
print("sum of digits:",sum1(n))

