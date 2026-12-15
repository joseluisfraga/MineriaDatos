
import sys


def periter(n):


    v0 = 3
    v1 = 0
    v2 = 2
    temp = 0
    
    if (n == 0):
        return v0
    if (n == 1):
        return v1
    if (n == 2):
        return v2
    
    while (n >= 3):	
        temp = v1 + v0
        v0 = v1
        v1 = v2
        v2 = temp
        n = n -1
        
    return temp

def perrecur(n):
    
    if (n == 0):
        return 3
    if (n == 1):
        return 0
    if(n == 2):
        return 2
    
    return perrecur(n-2) + perrecur(n-3)

if __name__ == '__main__':

    q = 0.0
    n = 3
    print("n\t q\n")

    
    while (periter(n-1)<10000):
        q = periter(n)/periter(n-1)
        print("%d\t %f\n"%(n,q))
        n = n + 1
    
    
    """
    while(n <= 50):
        q = periter(n)/periter(n-1)
        print("%d\t %f\n"%(n,q))
        n = n + 1
    """
    
