sen = input("enter your sentence:")
word = input("enter the word you want to ind the quantity of:")
count  = 0
for char in sen:
 if char == word:
       count = count + 1
print("the quantity of the word is:",count) 