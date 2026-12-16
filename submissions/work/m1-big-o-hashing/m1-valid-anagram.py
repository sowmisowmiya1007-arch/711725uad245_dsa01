def is_anagram(s, t):

    if len(s) != len(t):
        return False

    count = {}

    # Count each letter of s
    for char in s:
        if char in count:
            count[char] += 1
        else:
            count[char] = 1

    # Take away each letter of t
    for char in t:
        if char not in count:
            return False

        count[char] -= 1

        if count[char] < 0:
            return False

    return True


print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))