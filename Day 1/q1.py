# Write a function that takes a list of numbers and returns the sum of even numbers only.

def sum(lst):
    ans=0
    for i in lst:
        if i%2==0:
            ans+=i
        else:
            continue
    return ans

lst=[]

n=int(input("Enter how many numbers you want to take: "))
lst=[]
for i in range(n):
    lst.append(int(input("Enter the number: ")))

print("Total sum of even number is: ",sum(lst))