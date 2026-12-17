class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        num_neg = 0

        for i in nums:
            if i == 0:
                break
            if i < 0:
                num_neg += 1

        num_neg = num_neg - num_neg % 2

        curr_neg = 0
        first_neg = -1
        max_product = nums[0]
        curr_product = 1
        prefix_product = 1

        for i in range(len(nums)):
            if nums[i] > 0:
                curr_product *= nums[i]
                max_product = max(curr_product, max_product)

                if curr_neg > num_neg:
                    max_product = max(
                        max_product, curr_product // prefix_product
                    )

            elif nums[i] < 0:
                if first_neg == -1:
                    first_neg = i
                    prefix_product = curr_product * nums[i]

                curr_product *= nums[i]
                curr_neg += 1

                if curr_neg <= num_neg:
                    max_product = max(curr_product, max_product)

                elif i > first_neg:
                    max_product = max(
                        max_product, curr_product // prefix_product
                    )

                max_product = max(max_product, nums[i])

            else:
                max_product = max(0, max_product)
                curr_product = 1
                first_neg = -1
                curr_neg = 0
                prefix_product = 1

                num_neg = 0

                for j in range(i + 1, len(nums)):
                    if nums[j] == 0:
                        break
                    if nums[j] < 0:
                        num_neg += 1

                num_neg = num_neg - num_neg % 2

        return max_product