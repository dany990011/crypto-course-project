from q_permutations import q_permutation, Q0, Q1
from gfm import mds_multiply

def split_word(value):
    words = []
    for i in range(4):
        words.append(value & 0xFF)
        value >>= 8
    return words

#print(bytes(split_word(0x12345678)).hex(' '))

def combine_word(data):
    result = 0

    for i in range(4):
        result |= data[i] << (8 * i)
    return result


def h(x, L):
    data = split_word(x)
    keys = []
    for i in range(4):
        keys.append(split_word(L[i]))

    layers = [
    [Q1, Q0, Q0, Q1],
    [Q1, Q1, Q0, Q0],
    [Q0, Q1, Q0, Q1],
    [Q0, Q0, Q1, Q1],
    [Q1, Q0, Q1, Q0]
    ]

    for i in range(5):
        for j in range(4):
            data[j] = q_permutation(data[j],layers[i][j])
            if i < 4 : 
                data[j] ^= keys[3-i][j]
        print(bytes(data).hex(' '))

    data = mds_multiply(data)
    return combine_word(data)


x = 0x13020100

L = [
    0x12345678,
    0xABCDEF12,
    0x11223344,
    0x44332211
]

print(hex(h(x, L)))