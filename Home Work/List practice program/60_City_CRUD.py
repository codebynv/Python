# Menu-driven city list management with validation and clear feedback.

cities = []


while True:
    print("\n1.Add  2.Display  3.Update  4.Delete  5.Exit")
    choice = input("Choice: ").strip()

    if choice == "1":
        city = input("City: ").strip()
        if not city:
            print("City name cannot be empty.")
        elif any(existing.casefold() == city.casefold() for existing in cities):
            print("City already exists.")
        else:
            cities.append(city)
            print("City added.")

    elif choice == "2":
        if cities:
            for index, city in enumerate(cities, start=1):
                print(f"{index}. {city}")
        else:
            print("No cities available.")

    elif choice == "3":
        old = input("Old City: ").strip()
        index = next((i for i, city in enumerate(cities) if city.casefold() == old.casefold()), None)
        if index is None:
            print("City not found.")
            continue
        new = input("New City: ").strip()
        if not new:
            print("New city name cannot be empty.")
        elif any(city.casefold() == new.casefold() for i, city in enumerate(cities) if i != index):
            print("Another city with this name already exists.")
        else:
            cities[index] = new
            print("City updated.")

    elif choice == "4":
        city = input("Delete City: ").strip()
        index = next((i for i, value in enumerate(cities) if value.casefold() == city.casefold()), None)
        if index is None:
            print("City not found.")
        else:
            cities.pop(index)
            print("City deleted.")

    elif choice == "5":
        break
    else:
        print("Choose a valid option from 1 to 5.")
