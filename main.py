from uu import Error


print(""" _____              _    _         
|_   _|            | |  | |        
  | |_ __ __ _  ___| | _| |_   _   
  | | '__/ _` |/ __| |/ / | | | |  
  | | | | (_| | (__|   <| | |_| |_ 
  \_/_|  \__,_|\___|_|\_\_|\__, (_)
                            __/ |  
                           |___/   
                                   
                                   """)

while True:
    print("1. Add Application")
    print("2. View Application")
    print("3. Exit")
    try:
        query = int(input("Enter: "))
    except ValueError:
        print("\nInvalid input!\n")
        continue
    if query == 1:
        pass
    elif query == 2:
        pass
    elif query == 3:
        pass
    else:
        print("\nChoose one of those options!\n")