# δημιουργία αποθήκης
inventory = []


# CREATE
def add_product(inventory, product):
    inventory.append(product)
    print("Το προϊόν προστέθηκε")


# DELETE
def remove_product(inventory, product_id):
    for product in inventory:
        if product["id"] == product_id:
            inventory.remove(product)
            print("Το προϊόν αφαιρέθηκε")
            return

    print("Δεν βρέθηκε προϊόν με αυτό το ID")


# READ
def display_inventory(inventory):
    if not inventory:
        print("Η αποθήκη είναι άδεια")
        return

    for product in inventory:
        print("ID:", product["id"])
        print("Όνομα:", product["name"])
        print("Τιμή:", product["price"])
        print("Ποσότητα:", product["quantity"])
        print("-------------------")


# δημιουργία προϊόντων
product1 = {"id": 1, "name": "Laptop", "price": 1000, "quantity": 5}
product2 = {"id": 2, "name": "Mouse", "price": 20, "quantity": 30}
product3 = {"id": 3, "name": "Keyboard", "price": 50, "quantity": 15}

# χρήση συναρτήσεων
add_product(inventory, product1)
add_product(inventory, product2)
add_product(inventory, product3)

print("\nΑρχική αποθήκη:")
display_inventory(inventory)

# διαγραφή προϊόντος με id 2
remove_product(inventory, 2)

print("\nΑποθήκη μετά τη διαγραφή:")
display_inventory(inventory)

# δημιουργία αποθήκης
inventory = []


# DELETE
def remove_product(inventory, product_id):
    for product in inventory:
        if product["id"] == product_id:
            inventory.remove(product)
            print("Το προϊόν αφαιρέθηκε")
            return

    print("Δεν βρέθηκε προϊόν")


# READ
def display_inventory(inventory):
    if not inventory:
        print("Η αποθήκη είναι άδεια")
        return

    for product in inventory:
        print(product)
        print("-----------------")


# TOTAL VALUE
def calculate_total_value(inventory):
    total_value = 0

    for product in inventory:
        total_value += product["price"] * product["quantity"]

    print("Συνολική αξία αποθήκης:", total_value)


# MAIN PROGRAM
while True:

    print("\n--- MENU ---")
    print("1. Προσθήκη προϊόντος")
    print("2. Διαγραφή προϊόντος")
    print("3. Εμφάνιση αποθήκης")
    print("4. Συνολική αξία αποθήκης")
    print("5. Έξοδος")

    choice = input("Επιλογή: ")

    if choice == "1":
        id = int(input("ID: "))
        name = input("Όνομα: ")
        price = float(input("Τιμή: "))
        quantity = int(input("Ποσότητα: "))

        product = {
            "id": id,
            "name": name,
            "price": price,
            "quantity": quantity
        }

        add_product(inventory, product)


    elif choice == "2":
        product_id = int(input("Δώσε ID για διαγραφή: "))
        remove_product(inventory, product_id)


    elif choice == "3":
        display_inventory(inventory)


    elif choice == "4":
        calculate_total_value(inventory)


    elif choice == "5":
        print("Τέλος προγράμματος")
        break


    else:
        print("Μη έγκυρη επιλογή")

    import json


    # LOAD από αρχείο όταν ξεκινά το πρόγραμμα
    def load_from_file(filename="inventory.txt"):
        try:
            with open(filename, "r") as file:
                inventory = json.load(file)
                print("Τα δεδομένα φορτώθηκαν")
                return inventory

        except FileNotFoundError:
            print("Δεν υπάρχει αρχείο, δημιουργείται νέα αποθήκη")
            return []


    # SAVE σε αρχείο
    def save_to_file(inventory, filename="inventory.txt"):
        with open(filename, "w") as file:
            json.dump(inventory, file)

        print("Τα δεδομένα αποθηκεύτηκαν")


    # CREATE
    def add_product(inventory, product):
        inventory.append(product)
        print("Το προϊόν προστέθηκε")


    # DELETE
    def remove_product(inventory, product_id):
        for product in inventory:
            if product["id"] == product_id:
                inventory.remove(product)
                print("Το προϊόν αφαιρέθηκε")
                return

        print("Δεν βρέθηκε προϊόν")


    # READ
    def display_inventory(inventory):

        if not inventory:
            print("Η αποθήκη είναι άδεια")
            return

        for product in inventory:
            print("ID:", product["id"])
            print("Όνομα:", product["name"])
            print("Τιμή:", product["price"])
            print("Ποσότητα:", product["quantity"])
            print("-------------------")


    # TOTAL VALUE
    def calculate_total_value(inventory):

        total_value = 0

        for product in inventory:
            total_value += product["price"] * product["quantity"]

        print("Συνολική αξία αποθήκης:", total_value)


    # EXTRA λειτουργία → αναζήτηση προϊόντος
    def search_product(inventory, name):

        for product in inventory:
            if product["name"].lower() == name.lower():
                print(product)
                return

        print("Δεν βρέθηκε προϊόν")


    # φόρτωση δεδομένων
    inventory = load_from_file()

    # MAIN PROGRAM
    while True:

        print("\n--- MENU ---")
        print("1. Προσθήκη προϊόντος")
        print("2. Διαγραφή προϊόντος")
        print("3. Εμφάνιση αποθήκης")
        print("4. Συνολική αξία αποθήκης")
        print("5. Αναζήτηση προϊόντος")
        print("6. Αποθήκευση σε αρχείο")
        print("7. Έξοδος")

        choice = input("Επιλογή: ")

        # CREATE
        if choice == "1":

            id = int(input("ID: "))
            name = input("Όνομα: ")
            price = float(input("Τιμή: "))
            quantity = int(input("Ποσότητα: "))

            product = {
                "id": id,
                "name": name,
                "price": price,
                "quantity": quantity
            }

            add_product(inventory, product)


        # DELETE
        elif choice == "2":

            product_id = int(input("Δώσε ID για διαγραφή: "))
            remove_product(inventory, product_id)


        # READ
        elif choice == "3":

            display_inventory(inventory)


        # TOTAL VALUE
        elif choice == "4":

            calculate_total_value(inventory)


        # SEARCH
        elif choice == "5":

            name = input("Όνομα προϊόντος: ")
            search_product(inventory, name)


        # SAVE
        elif choice == "6":

            save_to_file(inventory)


        # EXIT
        elif choice == "7":

            print("Τέλος προγράμματος")
            break


        else:
            print("Μη έγκυρη επιλογή")