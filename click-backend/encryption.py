import string

BASE62 = string.digits + string.ascii_letters

def encode_base62(num):
    res = []
    while num > 0:
        num, rem = divmod(num, 62)
        res.append(BASE62[rem])
    return ''.join(res[::-1]) or '0'
