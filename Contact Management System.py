contacts = {}

while True:
    print("\n1.Add")
    print("2.View")
    print("3.Delete")
    print("4.Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email: ")

        contacts[name] = {
            "Phone": phone,
            "Email": email
        }

    elif choice == "2":
        for name, details in contacts.items():
            print(name, details)

    elif choice == "3":
        name = input("Enter name to delete: ")

        if name in contacts:
            del contacts[name]
            print("Deleted")

    elif choice == "4":
        break