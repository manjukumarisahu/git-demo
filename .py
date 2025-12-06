import datetime
import time

def set_alarm():
    """Sets an alarm and continuously checks the time."""
    # Get the alarm time from the user
    print("Set your alarm time.")
    print("Use 24-hour format: HH:MM:SS (e.g., 13:30:00 for 1:30 PM)")
    alarm_time = input("Enter alarm time (HH:MM:SS): ")

    # The format string we'll use to compare
    TIME_FORMAT = "%H:%M:%S"

    print(f"Alarm set for {alarm_time}. Waiting...")

    # Main loop to check the current time
    while True:
        # Get the current time and format it
        current_time = datetime.datetime.now().strftime(TIME_FORMAT)

        # Check if the current time matches the alarm time
        if current_time == alarm_time:
            print("\n🎉 ALARM! Time to Wake up! 🎉")
            # You can add code here to play a sound or open a file
            break
        
        # Wait for 1 second before checking again to avoid using too much CPU
        time.sleep(1)

# Run the function
if __name__ == "__main__":
    set_alarm()
