# to check given character uppercase lowercase or digit

ch= input("enter the charcter:")
if ch>="a" and ch<="z":
    print("character is lowercase")

elif ch>="0" and ch<="9":
    print("character is digit")

elif ch>="A" and ch<="Z":
    print("character is uppercase")

else:
    print("other character")