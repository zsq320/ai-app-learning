#include <stdio.h>

int main(){
    int arr[4] = {10,20,30,40};
    int *p = arr;
    int i;
    for( i = 0; i < 4; i++){
        printf("%d ", *p);
        p++;
    }
    printf("\n");
    printf("%d %d\n",arr[2], *(arr + 2));
    return 0;
}