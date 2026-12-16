def max_sum_subarray(nums, k):
    current_sum = sum(nums[:k])
    max_sum = current_sum

    for i in range(k, len(nums)):
        current_sum += nums[i] - nums[i-k]
        max_sum = max(max_sum, current_sum)

    return max_sum


print(max_sum_subarray([1, 2, 3, 4, 5], 2))