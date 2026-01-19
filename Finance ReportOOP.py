class transaction:
     def __init__(self,amount,catagory,date):
        self.date= date
        self.catagory= catagory
        self.amount=amount
     def __repr__(self):
         return f"{self.date} | {self.catagory} | Rs{self.amount}"
class account(transaction):
     def __init__(self,name,acc_no,balance):
         self.name=name
         self.acc_no=acc_no
         self.balance=balance 
         self.transactions=[]    
     def add_transaction(self):
        amo=int(input("Please enter your amount :"))
        cat=input ("On what did you spent it :")
        dat=input("Please enter date of Transaction in (YYYY/MM/DD) format :")
        if amo>int(self.balance):
            print("!You have Insufficient Balance for this Transaction!")
            return
        else:
          t=transaction(amo,cat,dat)
          self.transactions.append(t)
          self.balance-=amo
          print ("Transaction added sucessfully")
     def get_bal(self):
         print ("Current balance :Rs",self.balance)
     def repo(self):
         report={}
         for t in self.transactions:
              if t.catagory in report:
               report[t.catagory]+=t.amount
              else: 
               report[t.catagory]=t.amount
               print ("--------------Expense Report-----------")
               print (report)
               print ("-------------------------")
               print("Remaining balance :Rs",self.balance)
     def all_transaction(self):
         if not self.transactions:
             print("No transaction found")
         else:
             print("Your total transactions are :",len(self.transactions))
             print(self.transactions)
print ('-------------------------Expense report------------------------')
n=input("Please Enter your Name :")
a=int(input("Please Enter your acc no:"))
b=int(input("Please Enter your Balance :Rs"))
user=account(n,a,b)
while True:
    print ("Menu")
    print ("Press 1 to add Transaction")
    print ("Press 2 to Get report")
    print ("Press 3 to Get balance")
    print ("Press 4 to See all Transactions")
    print ("Press 5 to Exit")
    mi=int(input("Please choose a option :"))    
    if mi==1:
        user.add_transaction()
    elif mi==2:
        user.repo()
    elif mi==3:
        user.get_bal()
    elif mi==4:
        user.all_transaction()
    elif mi==5:
      print("Exiting the programe..........")
      break
    else:print ("!Invalid option selected!")