
def entryStart():
    import json
    import os
    from tabulate import tabulate

    if not os.path.exists("employee.json"):
        with open("employee.json", "w") as Data:
            json.dump([], Data)

    with open("employee.json", "r") as file:
        Data = json.load(file)

    def dataentry ():
        temp = []
        choice = "y"
        while choice == "y":
            employeeName =    input("Enter Your Name            : ")
            employeeAge = int(input("Enter Your Age             : "))
            Knowledge =       input("Whats Your Education Level?: ").upper()

            if Knowledge in ["MASTER", "MASTERS", "MASTERS DEGREE"]:
                IsEducated = True
            else:
                IsEducated = False 

            employeeid  = {
                        "Name" : employeeName,
                        "Age"  : employeeAge,
                        "Degree" : Knowledge,
                        "Masters Degree" : IsEducated
                        }
            
            temp.append(employeeid)
            choice = input("Do You Want To Continue? [y/n]  :").lower()
            print()

        print(tabulate(temp ,headers= "keys", tablefmt= "fancy_grid" ))   

        exitChoice = input('Press Any Key To Continue and "END" to restart.').upper()
        if exitChoice == "END":
            dataentry()
        else:
            return temp
        
    temp = dataentry()

    Data.extend(temp)
    with open("employee.json","w") as file:
        json.dump(Data, file, indent=4)

