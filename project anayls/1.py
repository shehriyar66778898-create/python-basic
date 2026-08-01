# def cal_sum(a,b):
#     sum=a+b
#     print(sum)
# cal_sum(10,30)
# cal_sum(10,30)
# cal_sum(10,30)

# def cal_sum(a,b):
#     return a+b
# sum=cal_sum(1,2)
# print(sum)

# def print_hello():
#     print("hello python")
# print_hello()
# print_hello()
# print_hello()
# print_hello()
# print_hello()

# def cal_avg(a,b,c):
#     sum=a+b+c
#     avg=sum/3
#     print(avg)
#     return avg
# cal_avg(98,34,23)


# def show(n):
#     if (n==0):
#         return
#     print(n)
#     show(n-1)
# show(5)

def fact(n):
    if(n==0 or n==1):
        return 1
    else:
        return n* fact(n-2)
print(fact(5))