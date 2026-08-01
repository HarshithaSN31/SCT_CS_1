print("Caesar Cipher Program")
print("Enter 'encrypt' to encrypt a message or 'decrypt' to decrypt a message.")
n=input("Enter your choice: ")
message=input("Enter your message: ")
shiftvalue=int(input("Enter the shift value (1-25):"))
result=" "
if n.lower()=="decrypt":
    shiftvalue=-shiftvalue
for char in message:
    if char .isalpha():
        if char .islower():
            start=ord('a')
        else:
            start=ord('A')
        new_char=chr((ord(char)-start+shiftvalue)%26+start)
        result += new_char
    else:
        result += char
print("Result:",result)