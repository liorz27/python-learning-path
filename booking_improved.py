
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


def confirm(name, service, hour, barber='Lior'):
    return f"Confirmed: {name} - {service} at {hour} with {barber}"

    
print("Bookings for today:")
print(confirm('Noa', 'Haircut', '10:00'))
print(confirm('Avi', 'Beard trim', '11:00', barber = 'Maya'))
print(confirm('Dana', 'Haircut', '14:00'))
