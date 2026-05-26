text = input("Enter a string: ")
reverse = ""
i = 0
length = 0
for ch in text:
    length += 1
i = length - 1
while i >= 0:
    reverse = reverse + text[i]
    i -= 1
if text == reverse:
    print("Palindrome")
else:
    print("Not a Palindrome")