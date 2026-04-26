again = 'y'
while again == 'y':
    text = input("Введіть число: ")
    while len(text) > 1:
        res = 1
        for i in text:
            res *= int(i)
        text = str(res)
    print(text)
    again = input("Do you want to continue? (y/n): ")