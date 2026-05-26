string = input("Enter a string: ")

longest = ""
current = ""

for ch in string:
    if ch not in current:
        current = current + ch
    else:
        if len(current) > len(longest):
            longest = current

        index = current.index(ch)
        current = current[index + 1:] + ch

if len(current) > len(longest):
    longest = current

print("Longest Substring:", longest)
print("Length:", len(longest))