print ("EXPENSE TRACKER\nTHIS HELPS YOU TO TRACK YOUR EXPENSES")
food = {"Catagory":"Food","amount":1000}
entertairment = {"Catogory":"Entertairment","amount":1000}
others = {"Catogory":"others","amount":1000}
print (food["amount"])
ex =[food,entertairment,others]
def men():
    print ("MENU\nPRESS 1 TO ADD EXPENSE\nPRESS 2 TO VIEW EXPENSE\nPRESS 3 TO VIEW TOTAL EXPENSE\nPRESS 4 TO VIEW CATOGORY TOTAL\nPRESS 5 TO EXIT")
while True:
 men()
 n=int(input("Please select a option :"))
 if n==1:
    c=int(input("1 for Food\n2 for Entertairment\n3 for Others\nEnter your catogory NO :"))
    if c<=len(ex):
        a=int(input("Enter your amount :"))
        ex[n-1]["amount"]=[0+a]
        print ("ADDING YOUR EXPENSE......")
        print (ex)
        print ("EXPENSE ADDED")
    else :
        print ("PLEASE ENTER A VALID NO")
 elif n==2:
    print ("Here is the list of all your expeses")
    print(ex)
 elif n==3:
    print("Your total expeses till today are :",food["amount"]+entertairment["amount"]+others["amount"])
 elif n==4:
    r=(input("Enter your catagory :"))
    if r=="food":
        print ("Your food expeses are :INR ",food["amount"])
    elif r=="entertairment":
        print ("Your entertairment expeses are :INR",entertairment["amount"])
    elif r=="others":
        print ("Your others expeses are :INR",others["amount"])
    else:
        print ("PLEASE ENTER A VALID CATAGORY")
 elif n==5:
    print ("GOODBYE\nHOPE YOU MANAGE YOU EXPENSES WISELY")
 else:
    print("INVALID MENU OPTION")

