def create_matrix(key):
    key = key.upper().replace("J", "I")
    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    seen = []
    for char in key + alphabet:
        if char.isalpha() and char not in seen:
            seen.append(char)
    return [seen[i:i+5] for i in range(0, 25, 5)]


key = "MONARCHY"
matrix = create_matrix(key)
print(matrix)
