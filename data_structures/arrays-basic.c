// #include <stdio.h>

// int main() {
//     int A[5];
//     int B[5] = {2, 4, 6, 8, 10};
//     int i;
//     for (i = 0; i < 5; i++) {
//         printf("%d ", B[i]);
//     }
//     printf("\n");
//     return 0;
// }
// #include <stdio.h>
// #include <stdlib.h> // Required for malloc and free

// int main() {
//     int* p;

//    p = (int*)malloc(5 * sizeof(int)); 

//     if (p == NULL) {
//         printf("Memory allocation failed!\n");
//         return 1;
//     }

//     for (int i = 0; i < 5; i++) {
//         p[i] = i * 10;
//         printf("Element %d: %d\n", i, p[i]);
//     }
//     free(p);
//     p = NULL; 

//     return 0;
// }


// #include <stdio.h>

// void fun1(int n)  
// {
//    if (n > 0)
//    { 
//       fun1(n - 1);      
//       printf("%d ", n); 
//    }
// }

// int main()
// {
//    int x = 3;
//    fun1(x);
//    return 0;
// }



#include <stdio.h>

void fun2(int n)  
{
   if (n > 0)
   { 
      printf("%d ", n); 
      fun2(n - 1);      
   }
}

int main()
{
   int x = 3;
   fun2(x); 
   return 0;
}