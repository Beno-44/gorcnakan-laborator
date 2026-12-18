def single_number_1(nums):
    res = 0
    for num in nums:
        res ^= num
    return res


if __name__ == "__main__":
    print(single_number_1([4, 1, 2, 1, 2]))  # 4
