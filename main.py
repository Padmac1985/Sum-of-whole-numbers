#Write a program to calculate the sum of whole numbers.

num = int(input(" Enter a positive number"))

sum = 0


for i in range(0, num + 1 ):
    sum += i

print(sum)

