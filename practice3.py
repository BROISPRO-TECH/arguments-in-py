no=int(input("Enter the number"))
def cube(a):
    return a*a*a

def checkdiv_by_3(a):
    if a % 3==0:
        return cube(a)
    else:
        print("nope u cant 👎👎👎👎👎👎👎👎")
checkdiv_by_3(no)      
print(checkdiv_by_3(no))
