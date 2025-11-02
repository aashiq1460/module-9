class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, speed_change):
        """Change the car's speed by speed_change, ensuring limits are respected."""
        new_speed = self.current_speed + speed_change

        if new_speed > self.max_speed:
            self.current_speed = self.max_speed
        elif new_speed < 0:
            self.current_speed = 0
        else:
            self.current_speed = new_speed

    def drive(self, hours):
        """Increase travelled distance based on current speed and time (in hours)."""
        distance_travelled = self.current_speed * hours
        self.travelled_distance += distance_travelled


def main():
    # Create a new car
    new_car = Car("ABC-123", 142)

    print("Initial Car Properties:")
    print(f"Registration Number: {new_car.registration_number}")
    print(f"Maximum Speed: {new_car.max_speed} km/h")
    print(f"Current Speed: {new_car.current_speed} km/h")
    print(f"Travelled Distance: {new_car.travelled_distance} km\n")

    print("Testing accelerate method:")
    new_car.accelerate(30)
    print(f"After +30 km/h: {new_car.current_speed} km/h")
    new_car.accelerate(70)
    print(f"After +70 km/h: {new_car.current_speed} km/h")
    new_car.accelerate(50)
    print(f"After +50 km/h: {new_car.current_speed} km/h")

    print(f"\nCurrent speed before emergency brake: {new_car.current_speed} km/h")
    new_car.accelerate(-200)
    print(f"After emergency brake (-200 km/h): {new_car.current_speed} km/h")
    print(f"\nFinal speed: {new_car.current_speed} km/h\n")

    print("Testing drive method:")
    new_car.travelled_distance = 2000
    new_car.current_speed = 60
    print(f"Starting distance: {new_car.travelled_distance} km")
    print(f"Current speed: {new_car.current_speed} km/h")

    new_car.drive(1.5)
    print(f"After driving 1.5 hours: {new_car.travelled_distance} km")

    print("\nAdditional drive tests:")
    test_car = Car("TEST-001", 120)
    test_car.accelerate(80)
    print(f"\nNew car - Speed: {test_car.current_speed} km/h, Distance: {test_car.travelled_distance} km")
    test_car.drive(2)
    print(f"After driving 2 hours: {test_car.travelled_distance} km")
    test_car.drive(0.5)
    print(f"After driving 0.5 hours: {test_car.travelled_distance} km")


if __name__ == "__main__":
    main()
