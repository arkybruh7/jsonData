import alldata
import dataentry
import dataextractions


try:
    from tabulate import tabulate
except ImportError:
    import functions
    functions.install("tabulate")
    from tabulate import tabulate

def userNeed():
    choice =int(input('''What do you wanna do? Press the respective number for the respective task:
    For Viewing All Data --> 1
    For Data Extractions --> 2
    For Data Entry --> 3
    Enter Your Choice (1/2/3) :'''))
    if choice == 1:
        alldata.alldata()
    elif choice == 2:
        dataextractions.dataextraction()
    elif choice == 3:
        dataentry.entryStart()
    else:
        print ("INVALID RANGE")
        userNeed()     
userNeed()  
