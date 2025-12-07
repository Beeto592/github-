print('================')
print('Area Calculator')
print('================')
height=0
base=0
side=0
length=0
width=0
radius=0
triangle = height*base/2
square=side**2
rectangle=length*width
circle = 3.14 * (radius ** 2)

print('1.triangle'
'2.square'
'3.rectangle'
'4.circle'
'5.quit')

shape = int(input('Choose the shape to calculate area(0-5):'))

if shape==1:
 height = int(input('Enter height:'))
 base = int(input('Enter base:'))
 triangle = height*base/2
 print(triangle)
elif shape==2:
 side=int(input('Enter side:'))
 square=side**2
 print(square)
elif shape==3:
 length=int(input('Enter length:'))
 width=int(input('Enter width:'))
 rectangle=length*width
 print(rectangle)
elif shape==4:
 radius=int(input('Enter radius:'))
 circle = 3.14 * (radius ** 2)
 print(circle)
else:
 print('end')

