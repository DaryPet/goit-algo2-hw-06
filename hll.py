import time
import math
import hashlib
import re


class HyperLogLog:
    def __init__(self, p=14):
        self.p = p
        self.m = 1 << p
        self.registers = [0] * self.m

    def _hash(self, value: str) -> int:
        """Stable 160-bit hash"""
        return int(hashlib.sha1(value.encode("utf-8")).hexdigest(), 16)

    def add(self, value: str):
        x = self._hash(value)
        j = x & (self.m - 1)
        w = x >> self.p

        # number of leading zeros + 1
        rank = 1
        while w & (1 << (159 - self.p - rank + 1)) == 0 and rank <= (160 - self.p):
            rank += 1
        self.registers[j] = max(self.registers[j], rank)

    def count(self) -> float:
        """Returns approximate unique elements count"""
        Z = 1.0 / sum(2.0**-r for r in self.registers)
        alpha = 0.7213 / (1 + 1.079 / self.m)
        E = alpha * self.m * self.m * Z

        if E <= 2.5 * self.m:
            V = self.registers.count(0)
            if V > 0:
                E = self.m * math.log(self.m / V)
        return E


def load_log_file(filename: str) -> list:
    """Load valid IPv4 addresses from a log file (any position in line)"""
    ips = []
    ip_pattern = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
    print(f"Looking for file: {filename}")
    try:
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.readlines()
            print(f"Total lines: {len(lines)}")
            for line in lines:
                matches = ip_pattern.findall(line)
                for ip in matches:
                    ips.append(ip)
            print(f"IPs found: {len(ips)}")
    except FileNotFoundError:
        print(f"File {filename} not found!")
    return ips


def exact_count_unique(ips: list) -> int:
    """Exact count of unique IPs using set"""
    return len(set(ips))


def hll_count_unique(ips: list) -> float:
    """Approximate count of unique IPs using HyperLogLog"""
    hll = HyperLogLog()
    for ip in ips:
        hll.add(ip)
    return hll.count()


def compare_methods(filename="data/lms-stage-access.log"):
    """Compare exact and HyperLogLog methods"""
    ips = load_log_file(filename)
    if not ips:
        print("No data available for analysis")
        return

    start_time = time.time()
    exact_count = exact_count_unique(ips)
    exact_time = time.time() - start_time

    start_time = time.time()
    hll_count = hll_count_unique(ips)
    hll_time = time.time() - start_time

    print("Comparison Results:")
    print(f"{'':25}Exact Count   HyperLogLog")
    print(f"{'Unique Elements':25}{exact_count:15.0f}{hll_count:15.0f}")
    print(f"{'Execution Time (s)':25}{exact_time:15.2f}{hll_time:15.2f}")
