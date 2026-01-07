print ("This is your to do list\nIt will help you to manage your task")

tasks=[{1:"Drink milk ", "status": "pending"},{2:"Study 4 pages" ,"status": "pending"}]
print (len(tasks))
print (tasks[1])
def menu():
    print ("PRESS 1 TO ADD TASK")
    print ("PRESS 2 TO VIEW ALL TASK")
    print ("PRESS 3 TO MARK TASK AS COMPLETED")
    print("PRESS 4 TO DELETE TASK")
    print ("PRESS 5 TO EXIT")
    return
menu()
op=int(input("Please select a option :"))
if op==1:
     t3=(input("YOUR TASK :"))
     print ("ADDING NEW TASK TO THE LIST.....")
     tasks.append ({3:t3,"status":"pending"})
     print ("TASK ADDED TO LIST")
     print (tasks)
elif op==2:
     print (tasks)
elif op==3:
    n=int(input("Please enter your task no :"))
    if  n <= len(tasks):
         tasks[n-1]["status"]="completed"
         print("MARKING TASK AS COMPLETE........")
         print(tasks)
    else:
         print("INVALID TASK NO")
elif op==4:
     N2=int(input("ENTER YOUR TASK NO :"))
     if N2<=len(tasks):
          tasks.remove[N2-1]
          print ("Removing task....")
          print (tasks)
     else:
          print ("NO TASK FOUND ON NO :",N2)
elif op==5:
     print ("GOODBYE")
else:
     print("Please enter a valid option")


    
    


    

