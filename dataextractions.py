
def dataextraction():
    import json
    import os
    import sys
    from tabulate import tabulate
    import search

    
    
    path = "employee.json"
    if not os.path.exists(path):
        print(f"The file {path} doesnt exist.")
        sys.exit()

    with open("employee.json", "r") as file:
        data = json.load(file)

    requiredinfo = [] 
    keyNumber = int(input("In basis Of How many Keys Do You want to Search?"))

    if keyNumber == 1:
        key = input("Which key do you wanna search on basis of ").capitalize()
        DisplayInfo = search.finding(key,data)
        search.display(DisplayInfo)

    elif keyNumber == 2:
        key1 = input("Which key do you wanna search on basis of ").capitalize()
        key2 = input("Which key do you wanna search on basis of ").capitalize()
        DisplayInfo1 = search.finding(key1, data)
        DisplayInfo = search.finding(key2, DisplayInfo1)
        search.display(DisplayInfo)

    elif keyNumber == 3:
        key1 = input("Which key do you wanna search on basis of ").capitalize()
        key2 = input("Which key do you wanna search on basis of ").capitalize()
        key3 = input("Which key do you wanna search on basis of ").capitalize()
        DisplayInfo1 = search.finding(key1, data)
        DisplayInfo2 = search.finding(key2, DisplayInfo1)
        DisplayInfo = search.finding(key3, DisplayInfo2)
        search.display(DisplayInfo)
    
    elif keyNumber == 3:
        key1 = input("Which key do you wanna search on basis of ").capitalize()
        key2 = input("Which key do you wanna search on basis of ").capitalize()
        key3 = input("Which key do you wanna search on basis of ").capitalize()
        key4 = input("Which key do you wanna search on basis of ").capitalize()
        DisplayInfo1 = search.finding(key1, data)
        DisplayInfo2 = search.finding(key2, DisplayInfo1)
        DisplayInfo3 = search.finding(key3, DisplayInfo2)
        DisplayInfo = search.finding(key4, DisplayInfo3)
        search.display(DisplayInfo)

    else:
        print("Invalid No Of Keys")
   
   