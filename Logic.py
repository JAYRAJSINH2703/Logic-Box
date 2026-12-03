print("welcome to the pattern generater and number analyzer:")

print()

print("select an option :")

print()

while True:

 print("1. Right-angle Triangle")
 print("2. Pyramid")
 print("3. Left-angle Triangle")
 print("4. Analyzer a range of number ")
 print("5. Exit Program")

 print()
 print()

 choice=int(input("Enter Your Choice from 1 to 5 :-"))

 if(choice==1):
    for i in range (1,6):
        for j in range (i,0,-1):
           print("*",end=" ")
        print()

 elif(choice==2):
    n=int(input("Enter Number of Row :"))
    for i in range (1,n):
       for s in range (i,n-1):
          print(" ",end=" ")
       for j in range (2*i-1):
          print("*",end=" ")
       print()

 elif(choice==3):
    for i in range (1,6):
       for s in range(i,5):
          print(" ",end=" ")
       for j in range(i,0,-1):
          print("*",end=" ")
       print()

 elif(choice==4):
        
        num1=int(input("Enter Starting Number:"))
        num2=int(input("Enter Ending Number :"))
        sum=0
        for i in range (num1,num2+1):
            if i%2==0:
               print(i,"is Even Number")
            else:
               print(i,"is Odd Number")

            sum=sum+i

        print(f"Total From {num1} to {num2} is :",sum)
            

 elif(choice==5):
        print("Thank You For Wathing this Logic Box 😊")
        break
         

 else:
     print("Invalid Choice 😁")
