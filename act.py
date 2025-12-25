a=int(input("Enter A:"))
b=int(input("Enter B:"))
c=int(input("Enter C:"))
def circuit(a,b,c):
    x=a&b
    y=b|c
    z=b&c
    p=y&z
    q=x&p
    return q
print(circuit(a,b,c))