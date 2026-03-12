#10.02.2025
#mavzu:kodni mukammallashtirish
#shaxmat o'yini yangi versiya :)

shaxmat = [
    ['Tu1', 'Ot1', 'Fi1', 'Sh1', 'Fa1', 'Fi1', 'Ot1', 'Tu1'],
    ['Pi1', 'Pi1', 'Pi1', 'Pi1', 'Pi1', 'Pi1', 'Pi1', 'Pi1'],
    [' * ', ' * ', ' * ', ' * ', ' * ', ' * ', ' * ', ' * '],
    [' * ', ' * ', ' * ', ' * ', ' * ', ' * ', ' * ', ' * '],
    [' * ', ' * ', ' * ', ' * ', ' * ', ' * ', ' * ', ' * '],
    [' * ', ' * ', ' * ', ' * ', ' * ', ' * ', ' * ', ' * '],
    ['Pi2', 'Pi2', 'Pi2', 'Pi2', 'Pi2', 'Pi2', 'Pi2', 'Pi2'],
    ['Tu2', 'Ot2', 'Fi2', 'Sh2', 'Fa2', 'Fi2', 'Ot2', 'Tu2'],
]
count = 0

while True:
    count+=1
    print("Yurmoqchi bo'lgan donachangizning koordinatasini kiriting!")
    x1 = int(input('x1 = '))
    y1 = int(input('y1 = '))
    yurishKerak = shaxmat[x1-1][y1-1]
    
    print("Yurmoqchi bo'lgan koordinatangizni kiriting: ")
    x2 = int(input('x2 = '))
    y2 = int(input('y2 = '))
    
    
    if count % 2 == 1:
        if not shaxmat[x2-1][y2-1].endswith('1'):
        
            shaxmat[x2-1][y2-1] = yurishKerak
            shaxmat[x1-1][y1-1] = ' * '
            
            
            
            
            
            
            
    if count % 2 == 0:
        if not shaxmat[x2-1][y2-1].endswith('2'):
            shaxmat[x2-1][y2-1] = yurishKerak
            shaxmat[x1-1][y1-1] = ' * '

            
    print()

    for x in shaxmat:
        print(" ".join(x))
    print()
    