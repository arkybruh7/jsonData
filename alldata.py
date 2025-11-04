def alldata():  
    from tabulate import tabulate
    import json
    with open("employee.json", "r") as file:
        Data = json.load(file)
    print(tabulate(Data, headers = "keys" , tablefmt = "fancy_grid"))