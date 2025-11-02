import random


class Car:
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, speed_change):
        """Adjust the car's speed within valid limits."""
        new_speed = self.current_speed + speed_change

        if new_speed > self.max_speed:
            self.current_speed = self.max_speed
        elif new_speed < 0:
            self.current_speed = 0
        else:
            self.current_speed = new_speed

    def drive(self, hours):
        """Increase travelled distance based on speed and time."""
        distance_travelled = self.current_speed * hours
        self.travelled_distance += distance_travelled


def main():
    # Create a list of 10 car objects
    cars = []
    for i in range(1, 11):
        registration = f"ABC-{i}"
        max_speed = random.randint(100, 200)
        car = Car(registration, max_speed)
        cars.append(car)

    print("Starting the car race!")
    print("Race parameters:")
    print("- 10 cars")
    print("- Speed changes: -10 to +15 km/h per hour")
    print("- Race distance: 10,000 km")
    print("- Each car drives 1 hour per race hour\n")

    # Race simulation
    hour = 0
    race_finished = False

    while not race_finished:
        hour += 1
        print(f"Hour {hour}:")

        for car in cars:
            # Change speed randomly between -10 and +15 km/h
            speed_change = random.randint(-10, 15)
            car.accelerate(speed_change)
            car.drive(1)

            # Check if car finished the race
            if car.travelled_distance >= 10000:
                race_finished = True
                print(f"  🚩 {car.registration_number} has reached {car.travelled_distance:.1f} km! Race finished!")
                break
        else:
            # Runs if no car has finished this hour
            leader = max(cars, key=lambda x: x.travelled_distance)
            print(f"  Current leader: {leader.registration_number} ({leader.travelled_distance:.1f} km)")
            continue

        break  # Exit race loop when finished

    print(f"\n🏁 Race completed in {hour} hours!\n")

    # Print final results
    print("FINAL RACE RESULTS")
    print("=" * 75)
    print(
        f"{'Registration':<12} {'Max Speed':<12} {'Final Speed':<15} {'Distance (km)':<15} {'Status':<10}")
    print("-" * 75)

    # Sort cars by distance travelled
    cars.sort(key=lambda x: x.travelled_distance, reverse=True)

    for car in cars:
        status = "🏆 WINNER!" if car.travelled_distance >= 10000 else ""
        print(
            f"{car.registration_number:<12} {car.max_speed:<12} {car.current_speed:<15} {car.travelled_distance:<15.1f} {status:<10}"
        )

    print("=" * 75)


if __name__ == "__main__":
    main()
