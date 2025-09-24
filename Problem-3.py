# With a single integer as the input, generate the following until a = x [series of numbers as shown in below examples] 
# Output: (examples) 1) input a = 1, then output : 1 
# 2) input a = 2, then output : 1 
# 3) input a = 3, then output : 1, 3, 5 
# 4) input a = 4, then output : 1, 3, 5 
# 5) input a = 5, then output : 1, 3, 5, 7, 9 
# 6) input a = 6, then output : 1, 3, 5, 7, 9 
# 7) input a = x, then output : 1, 3, 5, 7, .......

# CODE: Conditional Odd Number Series

a = int(input("Enter a number: "))
count = 0
i = 1
while count < (a + 1) // 2:
    print(i, end=", " if count < (a + 1)//2 - 1 else "\n")
    i += 2
    count += 1