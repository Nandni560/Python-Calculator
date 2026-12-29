print("Welcome to my calculator")
History = []
while True:
    print("1.Calculation")
    print("2. View History")
    print("3.Exit")

    Menu = input("choose one option:")
    if Menu == "1":

        Number1 = float(input("Enter your first number: "))
        Number2 = float(input("Enter your second number: "))

        Operator = input("Choose your operation (+,-,%,*,/,//,**,P,s,r): ")

        Valid = False
        if Operator == "+":
            Result = Number1 + Number2
            print("Result:",Result )
            Valid = True
        elif Operator == "-": 
            Result = Number1 - Number2  
            print("Result:",Result)
            Valid = True
        elif Operator == "/":
            
            if Number2 == 0:
                print("Can't be divided from zero")
            else:
                Result = Number1 / Number2
                print("Result:",Result)
                Valid = True
            
            
        elif Operator == "*":
            Result = Number1 * Number2
            print("Result:",Result)
            Valid = True
        
        elif Operator == "%":
            if Number2 == 0:
                print("can't be done with zero")
            else:
                Result = Number1 % Number2
                print("Result:",Result)
                Valid = True 
            
        elif Operator == "//":
            Result = Number1 // Number2
            if Number2 == 0:
                print("Can't be divided by zero")
            else:
                Result = Number1 // Number2
                print("Result:",Result)
                Valid = True 
            
        elif Operator == "**":
            Result = Number1 ** Number2
            print("Result:",Result)
            Valid = True
        elif Operator == "p":
            Result = Number1 * Number2 / 100 
            print("Result:", Result)
            Valid = True
        else:
            print("Error")
        if Valid:
            History.append(f"{Number1} {Operator}{Number2} = {Result}")
        
    elif Menu == "2":
        if len(History) == 0:
            print("No calculation history")
        else:
            print("Calculation History:")
            for item in History:
                print(item)

    elif Menu == "3":
        print("Caluculator closed")  
        break  
   

    

   
    
 
