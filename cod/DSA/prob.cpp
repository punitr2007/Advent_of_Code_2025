#include <iostream>
#include <vector>
#include <algorithm>

class Solution {
public:
    std::vector<int> factorial(int n) {
        std::vector<int> digits = {1};
        
        for (int x = 2; x <= n; x++) {
            int carry = 0;
            for (int i = 0; i < digits.size(); i++) {
                int product = digits[i] * x + carry;
                digits[i] = product % 10;
                carry = product / 10;
            }
            while (carry) {
                digits.push_back(carry % 10);
                carry /= 10;
            }
        }
        
        std::reverse(digits.begin(), digits.end());
        return digits;
    }
};

int main() {
    Solution solution;
    int n = 5;
    std::vector<int> result = solution.factorial(n);
    
    std::cout << n << "! = ";
    for (int digit : result) {
        std::cout << digit;
    }
    std::cout << std::endl;
    
    return 0;
}