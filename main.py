lab_stations = {
    "Chemistry Bench": {
        "equipment": ["Beakers", "Burette", "Pipette"],
        "is_available": True
    },
    "Physics & Electronics": {
        "equipment": ["Oscilloscope", "Multimeter", "Breadboard"],
        "is_available": False
    },
    "Biochemistry Station": {
        "equipment": ["Microscope", "Centrifuge", "Petri Dishes"],
        "is_available": True
    }
}

while True:
    print("\n--- LAB MANAGER MENU ---")
    print("1. View All Stations")
    print("2. Book a Station")
    print("3. Exit")
    
    choice = input("Enter your choice (1-3): ")
    
    if choice == "1":
        print("\n--- CURRENT LAB STATIONS ---")
        for station_name in lab_stations:
            station_info = lab_stations[station_name]
            
            if station_info["is_available"]:
                status = "Available"
            else:
                status = "Currently in Use"
                
            print(f"Station: {station_name}")
            print(f"Equipment: {', '.join(station_info['equipment'])}")
            print(f"Status: {status}")
            print("-" * 30)
            
    elif choice == "2":
        print("\n--- BOOK A STATION ---")
        station_to_book = input("Enter the exact name of the station you want to book: ")
        
        if station_to_book in lab_stations:
            if lab_stations[station_to_book]["is_available"]:
                lab_stations[station_to_book]["is_available"] = False
                print(f"Success! You have booked the {station_to_book}.")
            else:
                print(f"Sorry, the {station_to_book} is currently occupied.")
        else:
            print("Error: Station name not found. Please check your spelling and try again.")
            
    elif choice == "3":
        print("Exiting Lab Manager. Goodbye!")
        break
    else:
        print("Invalid choice! Please enter a number between 1 and 3.")
