n = int(input("Enter a number: "))

# Sum of Digits
s = 0
temp = n
while temp > 0:
    s += temp % 10
    temp //= 10
print("Sum of Digits =", s)

# Reverse Number
rev = 0
temp = n
while temp > 0:
    rev = rev * 10 + temp % 10
    temp //= 10
print("Reverse =", rev)

# Count Digits
print("Count Digits =", len(str(n)))

# Even or Odd
if n % 2 == 0:
    print("Even")
else:
    print("Odd")

# Prime Number
if n > 1:
    for i in range(2, n):
        if n % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime")

# Factorial
fact = 1
for i in range(1, n + 1):
    fact *= i
print("Factorial =", fact)

# Factors
print("Factors:", end=" ")
for i in range(1, n + 1):
    if n % i == 0:
        print(i, end=" ")
print()

# Palindrome
if n == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

# Armstrong
length = len(str(n))
arm = 0
temp = n
while temp > 0:
    d = temp % 10
    arm += d ** length
    temp //= 10

if arm == n:
    print("Armstrong")
else:
    print("Not Armstrong")

# GCD
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

while b:
    a, b = b, a % b

print("GCD =", a)
