print ("PASSWORD VALIDATOR\nIt helps you to check your password strenth")
a=0

while a<=10:
    n=input("Please enter your password :")   
    has_upper= any(c.isupper() for c in n)
    has_number=any(c.isdigit() for c in n)
    has_special=any(not c.isalnum() for c in n)
    has__lower=any(c.islower() for c in n)
    if len(n)==0:
       print ("NO password enterered")
    elif len(n)<=8:
       print ("Too Short Password")
    elif len(n)>=8 and has_upper and has__lower and has_number and has_special:
       print ("Strong password")
    elif len(n)>=8 and has_upper and has__lower and has_number:
       print ("Moderate password - special character missing")
    elif len(n)>=8 and has__lower and has_upper :
       print ("Moderate password - Please enter a number and special character")
    elif len(n)>=8 and has__lower:
       print ("Weak password - Please use a number , a capital letter and special character")
    else:
       print ("Weak password - Must Change")
a+=1


