with open('shakespeare.txt', 'r', encoding='utf-8') as f:
    text = f.read()
    # print(len(text))
    # print(text[:1000])
    #
    chars = sorted(list(set(text)))
    vocab_size = len(chars)
    # print(''.join(chars))
    # print(vocab_size)
    #
    stoi = { ch:i for i,ch in enumerate(chars) }
    itos = { i:ch for i,ch in enumerate(chars) }
    encode = lambda s: [stoi[c] for c in s] # string -> integers[]
    decode = lambda l: ''.join([itos[i] for i in l]) # integers[] -> string
    # print(encode("hii there"))
    # print(decode(encode("hii there")))

    import torch
    data = torch.tensor(encode(text), dtype=torch.long)
    # print(data.shape, data.dtype)
    # print(data[:100])

    
