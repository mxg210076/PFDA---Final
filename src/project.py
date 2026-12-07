
# US Time Zone Converter

# Dictionary containing states and their time zone offsets
states = {
    "Alabama": -6,
    "Alaska": -9,
    "Arizona": -7,
    "Arkansas": -6,
    "California": -8,
    "Colorado": -7,
    "Connecticut": -5,
    "Delaware": -5,
    "Florida": -5,
    "Georgia": -5,
    "Hawaii": -10,
    "Idaho": -7,
    "Illinois": -6,
    "Indiana": -5,
    "Iowa": -6,
    "Kansas": -6,
    "Kentucky": -5,
    "Louisiana": -6,
    "Maine": -5,
    "Maryland": -5,
    "Massachusetts": -5,
    "Michigan": -5,
    "Minnesota": -6,
    "Mississippi": -6,
    "Missouri": -6,
    "Montana": -7,
    "Nebraska": -6,
    "Nevada": -8,
    "New Hampshire": -5,
    "New Jersey": -5,
    "New Mexico": -7,
    "New York": -5,
    "North Carolina": -5,
    "North Dakota": -6,
    "Ohio": -5,
    "Oklahoma": -6,
    "Oregon": -8,
    "Pennsylvania": -5,
    "Rhode Island": -5,
    "South Carolina": -5,
    "South Dakota": -6,
    "Tennessee": -6,
    "Texas": -6,
    "Utah": -7,
    "Vermont": -5,
    "Virginia": -5,
    "Washington": -8,
    "West Virginia": -5,
    "Wisconsin": -6,
    "Wyoming": -7
}


def convert_time():

    print("\nUS TIME ZONE CONVERTER")
    print("----------------------")

    # Ask the user for their starting state
    starting_state = input("Where are you located? ")

    # Ask the user for the time
    entered_time = input("Enter the time (Example: 3:30 PM): ")

    # Ask where they want to convert the time
    destination_state = input("Where do you want to check? ")

    # Check if both states are in the dictionary
    if starting_state not in states:
        print("Starting state not found.")
        return

    if destination_state not in states:
        print("Destination state not found.")
        return

    # Separate hours and minutes
    time_parts = entered_time.split(":")

    hours = int(time_parts[0])
    minutes = int(time_parts[1][:2])

    # Check AM or PM
    period = time_parts[1][2:].strip().upper()

    if period == "PM" and hours != 12:
        hours = hours + 12

    elif period == "AM" and hours == 12:
        hours = 0

    # Convert the time into total minutes
    total_minutes = hours * 60 + minutes

    # Calculate the time difference
    difference = (
        states[destination_state] -
        states[starting_state]
    )

    # Apply the time difference
    total_minutes = total_minutes + (difference * 60)

    # Keep the time within 24 hours
    total_minutes = total_minutes % 1440

    # Convert back into hours and minutes
    new_hours = total_minutes // 60
    new_minutes = total_minutes % 60

    # Determine AM or PM
    if new_hours >= 12:
        new_period = "PM"
    else:
        new_period = "AM"

    # Convert to 12-hour format
    display_hours = new_hours % 12

    if display_hours == 0:
        display_hours = 12

    # Display the converted time
    print("\n----------------------")
    print("TIME CONVERSION RESULT")
    print("----------------------")

    print("Starting State:", starting_state)
    print("Starting Time:", entered_time)
    print("Destination:", destination_state)

    print(
        "Converted Time:",
        str(display_hours) + ":" +
        str(new_minutes).zfill(2),
        new_period
    )


# Run the program
convert_time()
