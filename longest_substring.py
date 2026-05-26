text = input("Enter a string: ")
max_len = 0
longest = ""
i = 0
while i < len(text):
    current = ""
    j = i
    while j < len(text):
        repeated = False
        k = 0
        while k < len(current):
            if current[k] == text[j]:
                repeated = True
                break
            k += 1
        if repeated:
            break
        current = current + text[j]
        if len(current) > max_len:
            max_len = len(current)
            longest = current
        j += 1
    i += 1
print("Longest Substring:", longest)
print("Length:", max_len)