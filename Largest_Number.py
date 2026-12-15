a = int(input('Enter First Number: '))
b = int(input('Enter Second Number: '))
c = int(input('Enter Third Number: '))

if a > b and a > c:
    print('A is Maximum')

elif b > a and b > c:
    print('B is Maximum')

elif c > a and c > b:
    print('C is Maximum')

else:
    print('Two or More Numbers are Equal')
