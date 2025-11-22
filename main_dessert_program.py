main_guests = [] 

dessert_guests = [] 

for i in range(3): 

    guest = "Guest " + str(i + 1) 

    choice = input("Choose 'main', 'dessert', 'both', 'none': ") 

    if choice == "main": 

        main_guests.append(guest) 

    elif choice == "dessert": 

        dessert_guests.append(guest) 

    elif choice == "both": 

        main_guests.append(guest)         

        dessert_guests.append(guest) 

    elif choice == "none": 

        pass 

print("Main courses needed:", len(main_guests)) 

print("Desserts needed:", len(dessert_guests)) 

print("Guests wanting main:", main_guests) 

print("Guests wanting dessert:", dessert_guests) 

 

 
