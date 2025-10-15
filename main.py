from bloom import BloomFilter, check_password_uniqueness
from hll import compare_methods


def run_password_check():
    bloom = BloomFilter(size=1000, num_hashes=3)

    existing_passwords = ["password123", "admin123", "qwerty123"]
    for password in existing_passwords:
        bloom.add(password)

    new_passwords = ["password123", "newpassword", "admin123", "guest"]
    results = check_password_uniqueness(bloom, new_passwords)

    for password, status in results.items():
        print(f"Password '{password}' - {status}.")


def run_hll_comparison():
    compare_methods(filename="data/lms-stage-access.log")


if __name__ == "__main__":
    print("=== Password Uniqueness Check ===")
    run_password_check()
    print("\n=== HyperLogLog vs Exact Count ===")
    run_hll_comparison()
