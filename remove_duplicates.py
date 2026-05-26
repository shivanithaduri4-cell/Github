text = input("Enter a string: ")
result = ""
i = 0
while i < len(text):
    exists = False
    j = 0
    while j < len(result):
        if text[i] == result[j]:
            exists = True
            break
        j += 1
    if not exists:
        result = result + text[i]
    i += 1
print("String after removing duplicates:", result)
