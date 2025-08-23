def hash_key(key):
    if isinstance(key, int):
        return key
    elif isinstance(key, float):
        return int(key)
    elif isinstance(key, str):
        p = 31
        m = 1e9 + 9
        hash_code = 0
        p_pow = 1
        for char in key:
            hash_code = (hash_code + (ord(char) - ord('a') + 1) * p_pow) % m
            p_pow = (p_pow * p) % m
        return int(hash_code)
    elif hasattr(key, '__class__'):
        return hash(str(id(key)))
    else:
        print("The provided key is not hashable!")
        return None

def compress_division(hash_code, N):
        return hash_code

def compress_MAD(hash_code, a, b, p, N):
        return ((a * hash_code + b) % p) % N

key1 = 123
key2 = 45.67
key3 = "example"

class A:
    def __init__(self, id):
        self.id = id
key4 = A(1)  # an object of a custom type

# Hash values
print('Hash codes: ')
print(hash_key(key1))  # 123
print(hash_key(key2))  # 45.0
print(hash_key(key3))  # Polynomial hash for the string "example"
print(hash_key(key4))  # Polynomial hash for the memory address of the object

# Compression examples
hash_code = 12345
print('Hash table index: ',compress_division(hash_code, 100))  # Division method
print('Hash table index: ',compress_MAD(hash_code, 2, 3, 10007, 100))  # MAD method
