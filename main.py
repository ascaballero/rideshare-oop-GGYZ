
from standard_ride import StandardRide
from premium_ride import PremiumRide
from dispatcher import RideDispatcher
from driver import DriverAccount
from passenger import PassengerAccount

def main():

    print("================================")
    print("      RIDE-HAILING SYSTEM")
    print("================================")

    # Create rides
    ride1 = StandardRide(10)
    ride2 = PremiumRide(5, "Chocolate")
    ride3 = StandardRide(8)
    ride4 = PremiumRide(3, "Vanilla Cookies")

    # Create ride queue
    ride_list = [ride1, ride2, ride3, ride4]

    # Dispatch rides
    dispatcher = RideDispatcher()
    dispatcher.process_ride_queue(ride_list)

    # Display ride status
    print("\n--- RIDE STATUS ---")

    for ride in ride_list:
        print(f"Completed: {ride.is_completed}")

    # Driver account
    print("\n--- DRIVER ACCOUNT ---")

    driver = DriverAccount("Juan", "ABC-1234")
    driver.add_rating(4.5)
    driver.add_rating(5.0)

    print(driver.get_rating_info())

    # Passenger account
    print("\n--- PASSENGER ACCOUNT ---")

    passenger = PassengerAccount("Maria")
    passenger.top_up_wallet(100.00)

    total_fare = sum(
        ride.calculate_fare() for ride in ride_list
    )

    print(f"Total payment: Php{total_fare:.2f}")

    passenger.pay_for_ride(total_fare)

    print("\nSYSTEM COMPLETED")


if __name__ == "__main__":
    main()
