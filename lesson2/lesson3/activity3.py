text = str(input("Enter a string: "))

print(len(text)) #length of the string

print(text[1]) #indexing

print(text[0:5]) #slicing

print(text[0:10:2]) #slicing, skipping letters by 2


revText = text[::-1] #reversing the string
text = revText

print("Reverse of Give String is:")
print(text)