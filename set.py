#remove duplicates from set
s={1,4,3,4,6,2,1}
print(s)

#count the unique words in the sentence
sentence="hello python set"
a=sentence.split()
s1=set(a)
count=0
for i in s1:
    count+=1
print("count is :",count)

#find the common element of 2 sets
s2={2,4,6,8}
s3={2,4,5,7}
print("common values of 2set :",s2&s3)

#find vowels present in a string
str1="hello world"
c=set()
for i in str1:
    if i=="a"or i=="e"or i=="i"or i=="o"or i=="u":
        c.add(i)
print("vowels present in ",str1," is ",c)

#check if all characters in the string are unique
str=("A","A","C","D")
s=set()
for i in str:
    if i not in s:
        s.add(i)
    elif i in s:
        print(str," is not a unique")
        break
    else:
        print(str," is unique")

#find the missing number in a set from 1 to n
n=11
set3={1,2,5,4,3,7,11}
miss=set()
for i in range(1,n):
    if i not in set3:
        miss.add(i)
print("missing values :",miss)

#find the first repeated element in a set
element=(1,4,3,7,6,9,1,4)
dup=set()
for i in element:
    if i in dup:
        print("1st repeated element: ",i)
        break
    else:
        dup.add(i)

#check weather a string is a pangram
string = "The quick brown fox jumps over the lazy dog"
p=set()
for i in string:
    if i!=" ":
        p.add(i.lower())
if len(p)==26:
    print("this sentence (",string,")is a pangram")
else:
    print("this sentence (",string,")is not a pangram")
