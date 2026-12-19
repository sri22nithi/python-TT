#Write a Python program to find the length of a string.
str="hello world"
print("length of string :",len(str))

#Write a Python program to convert a string into uppercase.
print("uppercase :",str.upper())

#Write a Python program to convert a string into lowercase.
print("lowercase :",str.lower())

#Write a Python program to reverse a string.
print("reverse :",str[::-1])

#Write a Python program to count the number of vowels in a string.
count=0
for i in str:
    if i=="a"or i=="e"or i=="i" or i=="o" or i=="u":
        count+=1
print("count vowels :",count)

#Write a Python program to count the number of consonants in a string.
c=0
for i in str:
    if i!="a" and i!="e" and i!="i" and i!="o" and i!="u":
        c+=1
print("count of consonents :",c)

#Write a Python program to check whether a string is a palindrome.
s="madam"
if s==s[::-1]:
    print("it is palindrome")
else:
    print("it is not a palindrome")

#Write a Python program to count the number of words in a string.
words="python programming language"
count=words.split()
print("count of words :",len(count))

#Write a Python program to replace a character in a string.
print("replace :",str.replace("e","E"))

#Write a Python program to find the occurrence of a character in a string
char="o"
print("occurance of",char,"is",str.count(char))



