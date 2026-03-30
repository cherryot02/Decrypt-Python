#decrypt
cipherText = input("Enter the coded text: ")
distance = int(input("Enter the distance value: "))

plainText = ""
for i in range(len(cipherText)): #traverse
    ASCII = ord(cipherText[i]) #get the ascii code
    cipherValue = ASCII - distance #substract to decrypt
    if cipherValue > 127: # adding if statement to satisfy 2nd check
        cipherValue = 127 - (distance - (1 - ASCII))
    a = (chr(cipherValue))
    plainText = plainText + a

print(plainText)
