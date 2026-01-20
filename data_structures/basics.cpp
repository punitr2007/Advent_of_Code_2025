// #include <iostream>
// using namespace std;
// int main() {
//     int A[5];
//     int B[5] = {2, 4, 6, 8, 10};
//     int i;
//     for (i = 0; i < 5; i++) {
//         cout << B[i] << " ";
//     }
//     cout << endl;
//     return 0;
// }
#include <iostream>

int main() {
    int* p = nullptr; 

    try {
        p = new int[5]; 
    } catch (std::bad_alloc& e) {
        std::cerr << "Memory allocation failed: " << e.what() << std::endl;
        return 1;
    }

    for (int i = 0; i < 5; i++) {
        p[i] = i * 10; 
        std::cout << "Element " << i << ": " << p[i] << std::endl;
    }

    delete[] p; 
    p = nullptr; 
    return 0;
}