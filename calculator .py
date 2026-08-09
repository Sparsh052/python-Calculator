a = float(input("Enter the number(a):"))
expression = str(a)
while True:
    op = input("Enter the operator(+,-,*,/,=):")

    if op=="=":
        break

    if op not in "+-*/" or len(op) !=1:
        print("Invalid Operator.")
        continue

    try:
        b = float(input("Enter the number(b):"))
    except ValueError:
        print("Invalid Number.")
        continue

    if(op=="+"):
        a += b
    elif(op=="-"):
        a -= b
    elif(op=="*"):
        a *= b
    elif(op=="/"):
        if(b==0):
            print("Zero cannot be divide.")
            continue
        a /= b

    expression += " " +op+ " " + str(b)

print(expression,"=", a)