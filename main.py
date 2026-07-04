import os

houses = []

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# welcome screen
def Welcome():
    while True:
        clear_screen()  
        print("=" * 50)
        print("RENTAL NEXUS".center(50))
        print("=" * 50)
        print("1. ADD HOUSE FOR RENT")
        print("2. LOOKING HOUSE FOR RENT")
        print("3. EXIT")
        
        choice = input("Enter Your Choice: ") 
        
        if choice == "1":
            clear_screen()
            owner_menu()
            
        elif choice == "2":
            clear_screen()
            Customer_Menu()
            
        elif choice == "3":
            clear_screen()
            print("Thanks for choosing Rental Nexus!") 
            break  
            
        else:
            print("Invalid option! Please try again.")
            input("\nPress Enter to continue...")

# OWNER MENU
def owner_menu():
    """Special submenu specifically for property owners"""
    while True:
        clear_screen()
        print("=" * 40)
        print(" OWNER DASHBOARD ".center(40))
        print("=" * 40)
        print("1. VIEW MY RENTAL PROPERTIES")
        print("2. ADD NEW PROPERTY FOR RENT")
        print("3. BACK TO MAIN MENU")
      
        owner_choice = input("Enter Owner Option: ").strip()
        
        if owner_choice == "1":
            clear_screen()
            owner_name = input("Enter your name to check your listings: ").strip()
            print("\n" + "-" * 40)
            found_any = False
            # Loop through our list 
            for prop in houses:
                if prop["owner"].lower() == owner_name.lower():
                    print(f"\n-> Type:   {prop['type']}")
                    print(f"   Street: {prop['Location'].title()}")
                    print(f"   Rent:   ${prop['rent']}/month")
                    print("-" * 40)
                    found_any = True
                    
            if not found_any:
                print(f"\nNo properties found under the name '{owner_name}'.")
            
            input("\nPress Enter to continue...")

        elif owner_choice == "2":
            clear_screen()
            print("\n" + "=" * 40)
            print(" ADD NEW PROPERTY ".center(40))
            print("=" * 40)
            
            owner_name = input("Enter Owner Name: ").strip()
            owner_contact = input("Enter Your contact: ").strip()
            
            while True:
                owner_email = input("Enter Your Email: ").strip()
                if "@" in owner_email and owner_email.endswith("gmail.com"):
                    break
                else:
                    print("Invalid email! Please enter a valid Gmail address (must end with @gmail.com)")
            
            print("\nSelect Property Type:")
            print("1. Apartment")
            print("2. Flat")
            print("3. House")
            type_choice = input("Choose: ").strip()
           
            if type_choice == "1":
                prop_type = "Apartment"
            elif type_choice == "2":
                prop_type = "Flat"
            elif type_choice == "3":
                prop_type = "House"
            else:
                print("Invalid type! Defaulting to 'Other'.")
                prop_type = "Other"
                
            Location_name = input("Enter Location: ").strip()
            rent_price = input("Enter Monthly Rent: ").strip()
            
           
           
            new_property = {
                "owner": owner_name,
                "contact": owner_contact,
                "Email": owner_email,
                "type": prop_type,
                "Location": Location_name.lower(),
                "rent": rent_price
            }
            
            houses.append(new_property)
            print(f" Your {prop_type} in '{Location_name}' has been listed successfully!")
            input("\nPress Enter to continue...")
        
        elif owner_choice == "3":
            break
          
        else:
            print("\nInvalid choice!")
            input("\nPress Enter to continue...")

# CUSTOMER MENU
def Customer_Menu():
    while True:
        clear_screen()
        print("\n" + "=" * 40)
        print(" CUSTOMER PORTAL ".center(40))
        print("=" * 40)
        print("1. SEARCH PROPERTIES BY LOCATION:")
        print("2. FILTER BY PROPERTY TYPE:")
        print("3. VIEW ALL AVAILABLE PROPERTIES:")
        print("4. BACK TO MAIN MENU:")

        customer_choice = input("Enter Customer Option: ").strip()
        
        if customer_choice == "1":
            clear_screen()
            print("\n" + "=" * 40)
            print(" SEARCH BY LOCATION ".center(40))
            print("=" * 40)
            search_street = input("Enter Location: ").strip().lower()
            
            print("\n" + "-" * 40)
            found_any = False
            for prop in houses:
                if search_street in prop["Location"]:
                    print(f"\n Property Type: {prop['type']}")
                    print(f" Location:     {prop['Location'].title()}")
                    print(f" Rent:         ${prop['rent']}/month")
                    print(f" Owner name:   {prop['owner']}")
                    print(f" Owner contact:{prop['contact']}")
                    print(f" Owner Email:  {prop['Email']}")
                    print("-" * 40)
                    found_any = True
            
            if not found_any:
                print("\nNo properties found on that street at the moment.")
            
            input("\nPress Enter to continue...")
        
        elif customer_choice == "2":
            clear_screen()
            print("\n" + "=" * 40)
            print(" FILTER BY PROPERTY TYPE ".center(40))
            print("=" * 40)
            print("\n1. Apartment")
            print("2. Flat")
            print("3. House")
            filter_choice = input("Enter your option: ").strip()
            
            target_type = ""
            if filter_choice == "1":
                target_type = "Apartment"
            elif filter_choice == "2":
                target_type = "Flat"
            elif filter_choice == "3":
                target_type = "House"
            else:
                print("Invalid type selection!")
                input("\nPress Enter to continue...")
                continue
            
            clear_screen()
            print("=" * 40)
            print(f" AVAILABLE {target_type.upper()}S ".center(40))
            print("=" * 40)
            
            found_any = False
            for prop in houses:
                if prop["type"] == target_type:
                    print(f"\n Location:     {prop['Location'].title()}")
                    print(f" Rent:         ${prop['rent']}/month")
                    print(f" Owner name:   {prop['owner']}")
                    print(f" Owner contact:{prop['contact']}")
                    print(f" Owner Email:  {prop['Email']}")
                    print("-" * 40)
                    found_any = True
                    
            if not found_any:
                print(f"No {target_type}s are currently available for rent.")
            
            input("\nPress Enter to continue...")
            
        elif customer_choice == "3":
            clear_screen()
            print("=" * 40)
            print(" ALL AVAILABLE PROPERTIES ".center(40))
            print("=" * 40)
            
            if not houses:
                print("\nThe rental Property is currently empty.")
            else:
                for idx, prop in enumerate(houses, start=1):
                    print(f"{'=' * 40}")
                    print(f" PROPERTY{idx} ".center(40))
                    print(f"{'=' * 40}")
                    print(f" Type:          {prop['type']}")
                    print(f" Location:      {prop['Location'].title()}")
                    print(f" Rent:          ${prop['rent']}/month")
                    print(f" Owner name:    {prop['owner']}")
                    print(f" Owner contact: {prop['contact']}")
                    print(f" Owner Email:   {prop['Email']}")
            
            input("Press Enter to continue...")
        
        elif customer_choice == "4":
            break
            
        else:
            print("\nInvalid choice!")
            input("\nPress Enter to continue...")

# Main Menu
def main():
    Welcome()
            
if __name__ == "__main__":
    main()