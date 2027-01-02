#include <stdio.h>

void swap_ptr(int *x,int *y){
    int t = *x;
    *x = *y;
    *y = t;
}
void swap_value(int x,int y){
    int t = x;
    x = y;
    y = t;
}

int main(){
    int a = 10, b = 20;
    swap_value(a,b);
    printf("a = %d  b=%d\n", a, b);
    swap_ptr(&a, &b); // 把 a、b 的地址传给函数
    printf("a=%d b=%d\n", a, b); // 再打印一次
    return 0;
}