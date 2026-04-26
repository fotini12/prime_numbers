def check(number):
    for num in range(2,number-1):
        print("check num",num)
        if number%num==0:
            return False
    return True

def start(max_value):
    array = []
    for num in range(1,max_value):
        print("num",num)
        result=check(num)
        print(result)
        if result is True:
            array.append(num)
    print(array)
    print(len(array))
    percentage = len(array) / max_value
    print(percentage)
