from gf import gf_multiply

MDS = [
    [0x01, 0xEF, 0x5B, 0x5B],
    [0x5B, 0xEF, 0xEF, 0x01],
    [0xEF, 0x5B, 0x01, 0xEF],
    [0xEF, 0x01, 0xEF, 0x5B]
]

def mds_multiply(data):
    result = []
    for i in range(4):
        acc = 0
        for j in range(4):
            acc ^= gf_multiply(MDS[i][j], data[j]) 
        result.append(acc)
    return result


#test
print(list(map(hex, mds_multiply([0x01, 0x00, 0x00, 0x00]))))