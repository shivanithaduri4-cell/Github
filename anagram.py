
str1 = input("Enter first string: ")
str2 = input("Enter second string: ")

s1 = ""
s2 = ""

for ch in str1:
    if ch != " ":
        s1 = s1 + ch.lower()

for ch in str2:
    if ch != " ":
        s2 = s2 + ch.lower()

count1 = 0
count2 = 0

for ch in s1:
    count1 += 1

for ch in s2:
    count2 += 1

if count1 != count2:
    print("Not Anagrams")
else:
    matched = True

    used = [0] * count2

    i = 0
    while i < count1:
        found = False
        j = 0

        while j < count2:
            if s1[i] == s2[j] and used[j] == 0:
                used[j] = 1
                found = True
                break
            j += 1

        if not found:
            matched = False
            break

        i += 1

    if matched:
        print("Anagrams")
    else:
        print("Not Anagrams")