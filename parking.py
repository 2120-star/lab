def calculate_fee(vehicle_type, hours):
    rates = {"two-wheeler": 20, "four-wheeler": 50, "heavy vehicle": 100}
    vehicle_type = vehicle_type.lower()
    if vehicle_type not in rates or hours < 0:
        return None
    return rates[vehicle_type] * hours

def main():
    vehicle = input("Enter vehicle type (two-wheeler/four-wheeler/heavy vehicle): ")
    hours = float(input("Enter parking duration in hours: "))
    fee = calculate_fee(vehicle, hours)
    if fee is None:
        print("Invalid vehicle type or duration")
    else:
        print("Vehicle type:", vehicle)
        print("Parking duration:", hours, "hours")
        print("Total parking fee: Rs.", fee)

if __name__ == "__main__":
    main()