num=int(input())
temp=num
rev=0
while temp>0:
    rev=(10*rev)+temp%10
    temp=temp//10
if rev==num:
    print("number is a palindrome")
else:
    print("it is not a palindrome")