def gf_multiply(a, b):
    result = 0
    check_right = 1
    for i in range(8):
        if b & check_right: 
            result = result ^ a
        a = a << 1
        if a > 0xFF:
            a = a ^ 0x169
        b = b >> 1

    return result

