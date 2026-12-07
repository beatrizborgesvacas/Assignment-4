class Jar:
    def __init__(self, capacity=12):
        if not isinstance(capacity, int) or capacity<0:
            raise ValueError
        self._capacity=capacity #maximum number of cookies
        self._size=0 #number of cookies initially in the jar



    def __str__(self): #return str with cookies
        return"🍪"*self._size

    def deposit(self, n): #check the deposit is valid and not exceeding capacity
        if n<0 or n+self._size>self._capacity:
            raise ValueError
        self._size+=n #add the deposited cookies to the current size

    def withdraw(self, n): #check the withdrawal is valid and not exceeding current size
        if n<0 or n>self._size:
            raise ValueError
        self._size-=n #remove withdrawn cookies from the current size

    @property
    def capacity(self): #return maximum capacity of jar
        return self._capacity

    @property #return current number of cookies in the jar
    def size(self):
        return self._size

