import datetime
print ("PERSONAL FINANCE ANALYZER")    
print("This programme helps you to analyse and budget your finances deeply")
expreport = []
def loadexpense():
    with open("expenses.txt","r") as file:
     for line in file:
        line = line.strip()
        if not line:
           continue
        if line:
           category,amount,date = line.split(",")
           expreport.append({"category":category,
                             "amount":amount,
                             "date" : date})
def menu():
   print ("MENU\nPress 1 to Add expense\nPress 2 to View expense\nPress 3 to View Total & Avearage\nPress 4 for Category Breakdown\nPress 5 to Export report\nPress 6 to Exit ")
def exporttofile():
   with open("expense.txt","w") as f:
        f.write("---Personal Finance Report--\n")
        f.write (f"Total entries :,len{expreport}\n\n")
        for item in expreport:
           line=f"Date:{item['date']}|Category{item['category']}|Amount{item['amount']}\n"
   print("Exporting your file............")
   print("File sucessfully exported")
loadexpense()
while True:
   menu()
   n= int(input("Please select your option :"))
   if n==1:
      c=input("Please enter your catogory :")
      a=input ("Please enter your amount :")
      d=input("Please enter your date(yyyy/mm/dd) :")
      if True:
         expreport.append({"category":c,
                           "amount":a,
                           "date":d})
   if n==2:
      print (expreport)
   elif n==3:
      startdate = datetime.date(2026,1,1)
      enddate = datetime.date(2026,1,7)
      days=enddate-startdate
      totaldays=abs(days.days)
      total=0
      for item in expreport:
         total+=int(item['amount'].replace("Rs","").strip())
      aver= total/totaldays
      print("Your total expenses in",totaldays,"are : Rs",total)
      print("Your per day spend is : Rs" ,aver)
      if total>=5000:
         print("Budget Exceed")
      else:
         continue
   elif n==4:
      foodtotal=sum (int(item['amount'].replace("Rs","").strip())for item in expreport if item["category"].strip().lower()=="food")
      traveltotal=sum(int(item['amount'].replace("Rs","").strip())for item in expreport  if item["category"].strip().lower()=="travel")
      entertairmenttotal=sum (int(item['amount'].replace("Rs","").strip())for item in expreport if item["category"].strip().lower()=="entertairment")
      print ("Your food expenses till today are : Rs",foodtotal)
      print ("Your Travel expenses till today are : Rs",traveltotal)
      print ("Your Entertairment expenses till today are : Rs",entertairmenttotal)
   elif n==5:
      if len(expreport)==0:
           print ("No entries to export")
      else:
         exporttofile()
   elif n==6:
      print ("Goodbye")
      break
   else:
      print ("invalid entry")
      
       