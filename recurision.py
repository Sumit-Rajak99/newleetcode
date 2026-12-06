def num(n):
    if n==0:
        return 1
    num(n-1)
    print(n,end=" ")

def num(n):
    if n==0:
        return n
    print(n,end=" ")
    num(n-1)

def num(n):
    
    if n==0:
        return 0
    return n+num(n-1)    
        
def num(n):
    if n==0:
        return 1
    return n*num(n-1)    

def num(n):
    if n==0:
        return 0
    rv=n%10
    return rv+num(n//10)
                
def num(n):
    if n==0:
        return 0

    count=1
    
    return count+num(n//10)
                    