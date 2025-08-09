import tiktoken

encoder = tiktoken.encoding_for_model("gpt-4o")

print("Vocab size", encoder.n_vocab)

text = "Amit is a good boy"
token = encoder.encode(text)
print("token : ", token)

my_tokens = [32, 2765, 382, 261, 1899, 8473]
decode = encoder.decode(my_tokens)
print("decode : ",decode)