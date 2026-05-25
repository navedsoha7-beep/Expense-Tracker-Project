#Expense Tracker Project

expenses=[]  #list of all expenses in the form of dictionary.

print("Welcome to the Expense Tracker!")

while True:
    
    print("===MENU===")
    print("1. To Add  Expense")
    print("2. To Veiw Expense")
    print("3. To Veiw Total Expense")
    print("4. To Exit")
    
    
    choice=int(input("Enter your choice: "))
    
    #1.ADD EXPENSE
    if choice==1:
        amount=float(input("Enter the amount: "))
        category=input("Enter the category: ")
        date=input("Enter the date (YYYY-MM-DD): ")
        
        expense={"amount":amount,"category":category,"date":date}
        expenses.append(expense)
        print("Expense added successfully!")
        
        
    #2.VEIW EXPENSE
    elif choice==2:
        if (len(expenses)==0):
            print("No expenses to show.")
        else:
            print("This is your all expenses:")
            count2=1
            for expense in expenses:
                print(f"{count}. Amount: {expense['amount']}, Category: {expense['category']}, Date: {expense['date']}")
                count+=1
                
                
                
    #3.VEIW TOTAL EXPENSE
    elif choice==3:
        total=0
        for expense in expenses:
            total+=expense['amount']
        print("\n Total expense: ",total)
        
    #4.EXIT
    elif choice==4:
        print("Thank you for using the Expense Tracker. Goodbye!")
        break
    
    else:
        print("Invalid choice. Please try again.")