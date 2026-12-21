s1 = "listen"
s2 = "silent"

if len(s1) != len(s2):
    print("Not Anagram")
else:
    for ch in s1:
        if ch not in s2:
            print("Not Anagram")
            break
    else:
        print("Anagram")