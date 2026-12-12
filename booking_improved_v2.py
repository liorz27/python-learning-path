def is_free(hour:str, booked:list[str])-> bool:
    """return true if the hour is free:"""
    return hour not in booked


def confirm(name:str, service:str, hour:str, barber:str='Lior')-> str:
    """returns the confirmation for the haircut book with the given deteils
    ARGS: NAME = CLIENT NAME; SERVICE = SERVICE TYPE; HOUR = HAIRCUT HOUR; BARBER= YOUR BARBER(LIOR DEFAULT)
    RETURNS: CONFIRMATION TEXT"""
    return f"Confirmed: {name} - {service} at {hour} with {barber}"


def main():
    booked = ["10:00", "14:00"]
    requests = ["10:00", "11:00", "14:00", "16:00"]
    print("Checking requests:")
    for hour in requests:
        availability = is_free(hour,booked)
        if availability: 
            print(f"{hour} - free")
        else: 
            print(f"{hour} - taken")

    print("Bookings for today:")
    print(confirm('Noa', 'Haircut', '10:00'))
    print(confirm('Avi', 'Beard trim', '11:00', barber = 'Maya'))
    print(confirm('Dana', 'Haircut', '14:00'))

if __name__ == "__main__":
    main()