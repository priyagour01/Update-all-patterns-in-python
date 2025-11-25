# 1️ Normal Increasing Star Pattern :
for i in range (5):
    print("*" * (i + 1))

#2️ Reverse Star Pattern   
# 5 stars se start, har row me stars kam hote jaate hain. 
for i in range(5, 0, -1):
    print("*" * i) 

# 3️ Pyramid Pattern
# Left side par spaces aur beech me odd number stars print hote hain → Pyramid shape.
for i in range(5):
    print(" " * (5 -i -1) + "*" * (2*i +1))    

# 4️ Number Pattern
# Har row me 1 se leke current row number tak numbers print.      
for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end="")
    print()        

# 5️ Alphabet Pattern
# A se start hoke har row me same letter repeat hota hai.
import string
letters = string.ascii_uppercase    #A B C .....

for i in range(5):
    print(letters[i] * (i + 1))

#6️ Hollow Square Pattern (Bonus)
# Sirf border par stars print hote hain, beech me space.
n = 5
for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print("*", end="")  
        else:
            print(" ", end="")
    print()              

# 7 Diamond Star Pattern
n = 5

# Upper part
for i in range(n): 
    print(" " * (n - i - 1) + "*" * (2*i + 1))

# Lower part
for i in range(n-2, -1, -1):
    print(" " * (n - i - 1) + "*" * (2*i + 1))    

# 8 Pascal’s Triangle Pattern 
from math import comb

n = 5
for i in range(n):
    print(" " * (n-i), end="")
    for j in range(i+1):
        print(comb(i, j), end=" ")
    print()

# 9 Butterfly Star Pattern
n = 5

# Upper wings
for i in range(1, n+1):
    print("*" * i + " " * (2*n - 2*i) + "*" * i)

# Lower wings
for i in range(n, 0, -1):
    print("*" * i + " " * (2*n - 2*i) + "*" * i)


# 10 Alphabet Shape Pattern (A, B, C)
for i in range(5):
    for j in range(5):
        if j == 0 or j == 4 or i == 2:
            print("*", end="")
        else:
            print(" ", end="")
    print()

# b pattern
for i in range(5):
    for j in range(4):
        if j == 0 or (i % 2 == 0 and j < 3) or (j == 3 and i % 2 != 0):
            print("*", end="")
        else:
            print(" ", end="")
    print()

# c pattern
for i in range(5):
    for j in range(5):
        if i == 0 or i == 4 or j == 0:
            print("*", end="")
        else:
            print(" ", end="")
    print()

# 11 Heart Pattern
for i in range(6):
    for j in range(7):
        if (i==0 and j%3!=0) or (i==1 and j%3==0) or (i-j==2) or (i+j==8):
            print("*", end="")
        else:
            print(" ", end="")
    print()
