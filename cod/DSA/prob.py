class Solution:
    def factorial(self, n):
        digits = [1]
        for x in range(2, n + 1):
            carry = 0
            for i in range(len(digits)):
                product = digits[i] * x + carry
                digits[i] = product % 10
                carry = product // 10
            while carry:
                digits.append(carry % 10)
                carry //= 10
        return digits[::-1]
solution = Solution()     
n = 5                     
result = solution.factorial(n)

