def addition3(a,b,c):
    return a+b+c

def test_add():
    assert addition3(2,3,4)==9
    assert addition3(0,0,0)==0
    assert addition3(-10,6,2)==-2