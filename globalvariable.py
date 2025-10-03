a = 10

def add(x, y):
    c = x+ y
    global a
    a = 4
    a = a+1
    print(a);
    return c


result = add(2,5)
print(result)
---------------------------------------------------------
a = 10   # Global variable

def outer():
    b = 20   

    def add(x, y):
        nonlocal b    
        global a      

        c = x + y
        a = a + 1   
        b = b + 1    

        print("Global a =", a)
        print("Nonlocal b =", b)
        return c

    result = add(2, 5)
    print("Result =", result)

outer()
print("Final global a =", a)