#include <iostream>
#include <vector>

/* ----------  Iterative binary search  ----------------- */
int binarySearch(const std::vector<int>& data, int x)
{
    int low = 0;
    int high = static_cast<int>(data.size()) - 1;

    while (low <= high) {
        // mid = floor((low + high)/2) – no overflow
        int mid = low + (high - low) / 2;

        if (data[mid] == x)          return mid;   // found
        else if (x < data[mid])      high = mid - 1;
        else                         low  = mid + 1;
    }
    return -1;                           // not found
}

/* ----------  Wrapper class  --------------------------- */
class BinarySearcher {
public:
    std::vector<int> data;

    explicit BinarySearcher(const std::vector<int>& arr) : data(arr) {}

    int find(int x) const {            // public interface
        return binarySearch(data, x);
    }
};

/* ----------  Demo main  --------------------------------- */
int main()
{
    /* A sorted array – the prerequisite for binary search */
    std::vector<int> sorted = {1, 3, 5, 7, 9, 11};

    BinarySearcher bs(sorted);

    /* Values we will look for */
    int queries[] = {7, 4, 1, 12};

    for (int q : queries) {
        int idx = bs.find(q);
        if (idx != -1)
            std::cout << "Value " << q
                      << " found at index " << idx << '\n';
        else
            std::cout << "Value " << q
                      << " not found in the array\n";
    }

    return 0;
}
