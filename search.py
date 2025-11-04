requiredinfo = []
def display(DisplayInfo):
        from tabulate import tabulate
        print(tabulate(DisplayInfo, headers="keys", tablefmt = "fancy_grid"))

def finding(key, data):
        if key == "Name":
            return Name(data)
        elif key == "Degree":
            return Degree(data)
        elif key == "Masters Degree":
            return MastersDegree(data)
        elif key == "Age":
            return Age(data)
        else:
            print("Invalid Key")
   
def Degree(data):
        SearchDegree = input("Enter Degree You Wanna Search For :")
        condition = "Degree"
        for i in range(0, len(data)):
            if data[i][f"{condition}"] == SearchDegree:
                requiredinfo.append(data[i])
                return requiredinfo

def Name(data):
        SearchName = input("What Name Do You wanna search for?  :")
        condition = "Name"
        for i in range(0, len(data)):
            if data[i][f"{condition}"] == SearchName:
                requiredinfo.append(data[i])
                return requiredinfo

   
def MastersDegree(data):
        boolean = bool(int(input("Show Data With Masters Degree(0/1) :")))
        condition = "Masters Degree"
        for i in range(0, len(data)):
            if data[i][f"{condition}"] == boolean:
                requiredinfo.append(data[i])

def Age(data):
        mini = int(input("Enter Minimum Age :"))
        maxi = int(input("Enter Maximum Age :"))
        condition = "Age"
        for i in range(0, len(data)):
            if data[i][f"{condition}"] >= mini and data[i][f"{condition}"] <= maxi:
                requiredinfo.append(data[i])
                return requiredinfo
            
