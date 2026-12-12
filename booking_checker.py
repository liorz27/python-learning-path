def confirm (name, service, hour):
    print(f"Confirmed: {name} - {service} at {hour}")
print("Bookings for today:")
confirm('Noa', 'Haircut', '10:00')
confirm('Avi', 'Beard trim', '11:00')
confirm('Dana', 'Haircut', '14:00')

booked = ["10:00", "14:00"]
requests = ["10:00", "11:00", "14:00", "16:00"]

def is_free(hour, booked):
    return hour not in booked


print("Checking requests:")
for hour in requests:
    availability = is_free(hour,booked)
    if availability: 
        print(f"{hour} - free")
    else: 
        print(f"{hour} - taken")

