import tiktoken

encoder = tiktoken.encoding_for_model("gpt-4o")

print("vocab size", encoder.n_vocab) #2,00,019

text = "My name is Amit"

# encoding
tokens = encoder.encode(text)
print("Encode : ",tokens) #[5444, 1308, 382, 136538]

# decoding
decode = encoder.decode(tokens)
print("Decode : ",decode) #My name is Amit