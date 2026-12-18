def single_number_2(nums):
    ones = 0
    twos = 0
    for num in nums:
        ones = (ones ^ num) & ~twos
        twos = (twos ^ num) & ~ones
    return ones


if __name__ == "__main__":
    print(single_number_2([2, 2, 3, 2]))  # 3
