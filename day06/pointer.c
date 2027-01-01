#include <stdio.h>

int main(){//程序入口
    int a = 10;
    int *p = &a;
    printf("a = %d\n",a);
    printf("p = %p\n",p);
    printf("*p = %d\n",*p);
    *p = 20;  // 顺着地址把a的值改成20
    printf("改后 a = %d\n", a);  // 打印a，预测是10还是20？
    return 0;
    }