from jar import Jar

import pytest #to test whether exceptions are raised

def test_init(): #create jar with default capacity
    jar=Jar()
    assert jar.capacity==12 #check default capacity is 12 and the jar starts empty
    assert jar.size==0

def test_str():
    jar = Jar() #create empty jar
    assert str(jar) == "" #check empty jar returns empty string
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar()
    jar.deposit(5)
    assert jar.size == 5
    jar.deposit(3)
    assert jar.size==8
    with pytest.raises(ValueError): #check deposit of more cookis than remain capacity raises error
        jar.deposit(5)
    with pytest.raises(ValueError): #check deposit of negative cookies raises error
        jar.deposit(-1)

def test_withdraw():
    jar = Jar()
    jar.deposit(5)
    jar.withdraw(2)
    assert jar.size==3
    jar.withdraw(3)
    assert jar.size==0
    with pytest.raises(ValueError):
        jar.withdraw(1)
    with pytest.raises(ValueError):
        jar.withdraw(-1)

