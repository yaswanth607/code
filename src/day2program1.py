firstnumber = int(input("enter first number: "))
secondnumber= int(input("enter second number: "))
operation=input("enter operation: ")
if operation == "+":
    print(f"sum:{firstnumber+secondnumber}")
elif operation== "-":
    print(f"difference: {firstnumber-secondnumber}")
elif operation == "*":
    print(f"product: {firstnumber*secondnumber}")
elif operation == "/":
    print(f"division: {firstnumber/secondnumber}")
elif operation== "%":
    print(f"modulus: {firstnumber%secondnumber}")
    
