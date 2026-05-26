str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

a = sorted(str1.lower())
b = sorted(str2.lower())

if a == b:
    print("Anagram")
else:
    print("Not Anagram")