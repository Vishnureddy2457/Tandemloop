#Imp Programs

# # def sunofdigits(n):
# #     sum=0
# #     for i in str(n):
# #         sum+=int(i)
# #     return sum

# # print(sunofdigits(567))

# # 1.method
# def rev(s):
#     for i in s:
#         b=int(s[::-1])

#     return b
# print(rev(""))

# # 2.method
# def rev(n):
#     revrs=0
#     while n>0:
#       digit=n%10
#       revrs=revrs*10+digit
#       n=n//10
      
#     return revrs
      
# print(rev(721))

# def fact(n):
#   prod=1
#   for i in range(1,n+1):
#     prod*=i
#   return prod
# print(fact(3))

# def midv(n):
#    s=str(n)
#    length=len(s)
#    mid=length // 2

#    if length%2==0:
#         return s[mid-1:mid+1]
#    else:
#         return s[mid]
# print(midv("Wonder"))

# def f_l(n):
#     s=str(n)
#     length=len(s)

#     f_l_sum=int(s[0])+int(s[-1])

#     if length>2:
#         m_sum=sum(int(i) for i in s[1:-1])
    
#     if f_l_sum==m_sum:
#         return True
#     else:
#         return False
# print(f_l(75547))

# def check_digits(n):
#     s = str(n)
#     first_digit = int(s[0])
#     last_digit = int(s[-1])
#     middle_digits = [int(digit) for digit in s[1:-1]]
    
#     # Check if all middle digits are less than both first and last digits
#     for digit in middle_digits:
#         if digit >= first_digit and last_digit:
#             return "false"
#     return "true"

# # Test cases
# print(check_digits(1672))  # Output: false
# print(check_digits(84719))  # Output: true


# def v_rev(n):
#   vowels=""
#   for i in n:
#     if i=="a" or i=="e" or i=="i" or i=="o" or i=="u":
#       vowels+=i

#   return vowels[::-1]
  
# print(v_rev("Helloworld"))

# def v_rev(n):
#   vowels=""
#   for i in n:
#     if i=="a" or i=="e" or i=="i" or i=="o" or i=="u":
#       c=0
#       for j in vowels:
#         if i==j:
#           c+=1
#       if c==0:
#         vowels+=i
#   return vowels[::-1]
  
# print(v_rev("Helloworld"))

# s="donkey"
# s1=""
# for i in s:
#   c=0
#   for j in s:
#     if i==j:
#       c+=1
      
#   if c==1:
#       s1+=i

# print(s1, end="")

# s="JohnWick"
# s1=""
# for i in s:
#   if i.islower():
#     s1+=i.upper()
#   elif i.isupper():
#     s1+=i.lower()
#   else:
#     s1+=i
# print(s1)

# s="ClassLeader"

# l=""
# u=""

# for i in s:
#   if i.isupper():
#     u+=i[::-1]
#   else:
#     l+=i
# cm=u[::-1]+l
# print(cm)

# a=[3, 1, 4, 1, 5, 9] 
# b=a[0]
# for i in a:
#     if i>b:
#         b+=i
# print(b)

# a=[3, 1, 4, 1, 5, 9] 
# b=a[0]
# for i in a:
#     if i>b:
#         b+=i
# print(b)

# a=[1, 2, 2, 3, 4, 4, 5] 

# u=[]

# for i in a:
#   c=0
#   for j in u:
#     if i==j:
#       c+=1
#   if c==0:
#     u.append(i)
# print(u)

# a=[1, 2, 3, 4, 5]

# for i in range(len(a)):
#     for j in range(i+1, len(a)):
#         if a[i] < a[j]:
#             temp = a[i]
#             a[i] = a[j]
#             a[j] = temp
# print(a)

# a=[1, 2, 3, 4, 5]
# b=a[::-1]
# print(b)


# a=[1, 2, 3, 4, 5]
# sum=0
# for i in a:
#     if i%2==0:
#         sum+=i
# print(sum)

# a=[0, 1, False, 2, '', 3]
# t=[]
# f=[]
# for i in a:
#     if i==0 or i=='' or i==False or i==None:
#         f.append(i)
#     else:
#         t.append(i)
# print(t)
       
# s="mom"
# s1=""
# for i in s:
#   s1=i+s1

# if s==s1:
#   print("palindrome")
# else:
#   print("not palindrome")

# n="hello world"
# vowels=""
# con=""
# for i in n:
#     if i=="a" or i=="e" or i=="i" or i=="o" or i=="u":
#       vowels+=i
#     else:
#        con+=i
# print(con)

# s="hello world"
# s1=""
# for i in range(len(s)):
#   if i==0 or s[i-1] ==" ":
#     s1+=s[i].upper()
#   else:
#     s1+=s[i]
# print(s1)

# s="12"

# s1=0
# for c in s:
#   digit=ord(c)-ord("0")
#   s1=s1*10+digit
  
# print(type(s1))


# s="123456"
# v=True

# for i in s:
#     if i=="0" or i=="1" or i=="2" or i=="3" or i=="4" or i=="5" or i=="6" or i=="7" or i=="8" or i=="9":
#         v=True
#     else:
#         v=False
#         break
# if v==True:
#     print("it is a number")

# s="hello world"
# c="l"

# count=0
# for i in s:
#     if i==c:
#         count+=1
# print(count)

# arr=[["name", "Alice"], ["age", 25]]
# obj={}

# for keys,values in arr:
#   obj[keys]=values

# print(obj)
  
# obj1={"a": 1, "b": 2}
# obj2={"b": 3, "c": 4}

# objmix={}

# for key in obj1:
#   objmix[key]=obj1[key]

# for key in obj2:
#   objmix[key]=obj2[key]
  
# print(objmix)

# obj={"a": 1, "b": 2}
# count=len(obj)
# print(count)

# obj={'a': 1, 'b': 3, 'c': 4}
# arr=[]

# for i in obj:
#   arr+=i
  
# print(arr)

# obj={'a': 1, 'b': 3, 'c': 4}

# arr=[]

# for i in obj:
#   arr+=[obj[i]]

# print(arr)

# obj={}

# for i in obj:
#   print("it is not empty")
#   break
# else:
#   print("it is empty")

# st="rebels"
# vowels="aeiouAEIOU"

# mid=len(st)//2
# ft=st[:mid]
# ls=st[mid:]

# v1=0
# v2=0

# for i in ft:
#   for j in vowels:
#     if i==j:
#       v1+=1

# for i in ls:
#   for j in vowels:
#     if i==j:
#       v2+=1
      
# if v1==v2:
#   print(True)
# else:
#   print(False)

# arr = [ 34, 88, 423, 121, 2382, 10]  # Example input
# count = 0

# for num in arr:
#   n=num
#   last=n%10
#   while n>=10:
#     n=n//10
#     first=n
#     if first==last:
#       count+=1
  
# print(count)

# a=[ 7, 4, 7, 23, 10 ]

# for i in a:
#   n=i+1
#   c=0
  
#   for j in range(1,n+1):
#     if n%j==0:
#       c+=1
    
#   if c==2:
#     print(i, end=" ")

# a=[ 61, 4, 6, 7, 120 , 10 ]
# n=5
# prod=1

# for i in range(1,n+1):
#   prod*=i

# for i in range(len(a)):
#   if a[i]==prod:
#     print(i)


# b="7473183"
# a=[]

# for i in b:
#     a+=[i]
# sum=0
# uni=[]

# for i in range(len(a)):
#     c=0
#     for j in range(len(a)):
#         if a[i]==a[j]:
#             c+=1
#     if c==2:
#         uni.append(a[i])
#     else:
#         sum+=i
# print(sum)


s="Vishnu RedDy"
vov="aeiouAEIOU"
vol=[]
c=[]

for i in s:
    if i==" ":
        continue
    if i in vov:
        vol+=i
    else:
        c+=i
print("vowels:",vol,"consonants:",c)
