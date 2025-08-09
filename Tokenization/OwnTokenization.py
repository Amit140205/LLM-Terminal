text = input("Enter text : ")
print(text)

def encode(text):
    arr = text.split(" ")
    print(arr)
    encode_arr = []
    for word in arr:
        temp = 0
        for c in word:
            # print(c)
            # print(ord(c))
            temp += ord(c)
        # print(temp)
        encode_arr.append(temp)

    return encode_arr


print(encode(text))