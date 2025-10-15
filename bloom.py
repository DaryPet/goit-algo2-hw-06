class BloomFilter:
    def __init__(self, size, num_hashes):
        self.size = size
        self.num_hashes = num_hashes
        self.bit_array = [0] * size

    def add(self, item):
        for i in range(self.num_hashes):
            hash_val = hash(f"{item}_{i}") % self.size
            self.bit_array[hash_val] = 1

    def contains(self, item):
        for i in range(self.num_hashes):
            hash_val = hash(f"{item}_{i}") % self.size
            if self.bit_array[hash_val] == 0:
                return False
        return True


def check_password_uniqueness(bloom_filter, passwords):
    results = {}
    for password in passwords:
        if bloom_filter.contains(password):
            results[password] = "already used"
        else:
            results[password] = "unique"
    return results
