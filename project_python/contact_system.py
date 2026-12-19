contacts = {}

while True:
    print("\n ===== CONTECT BOOK =====")
    print("1. Add contact")
    print("2. View contacts")
    print("3. Update contact")
    print("4. Delete contact")
    print("5. Exit")

    choice = input("Enter Choice : ")

    # Add contact
    if choice == "1":
        name = input("Enter name : ").strip()

        if name in contacts:
            print("Contact Already Exixts !")
        else:
            phone = input("Enter phone : ")
            email = input("Enter Email : ")
            address = input("Enter Address : ")

            contacts[name] = {
                "phone" : phone,
                "email" : email,
                "address" : address
            }
            print("Contact Added Successfully !")

    # View Contact
    elif choice == "2":
        if not contacts:
            print("No Contact Found !")
        else:
            for name , details in contacts.items():
                print("\n Name : " , name)
                print("phone : " , details["phone"])
                print("Email : " , details["email"])
                print("Address : " , details["address"])

    # Update Contact
    elif choice == "3":
        name = input("Enter name : ").strip()

        if name in contacts:
            contacts[name]["phone"] = input("New Phone : ")
            contacts[name]["email"] = input("New Email : ")
            contacts[name]["address"] = input("New Address : ")
            print("Contact Updated !")
        else:
            print("Contact Not Found !")

    # Delete Contact
    elif choice == "4":
        name = input("Enter name : ").strip()
        if name in contacts:
            del contacts[name]
            print("Contact Deleted !")
        else:
            print("Contact Not Found !")

    # Exit
    elif choice == "5":
        print("Exixting...")
        print("Good bye")
        break 
    else:
        print("Invalid Choice !")