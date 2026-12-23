import subprocess
import re

def check_gpio_status(chip="gpiochip0"):
    """
    Check the occupancy status of all GPIO pins under the specified gpiochip.
    Returns a dictionary: {pin number: (occupancy status, consumer name)}
    """
    try:
        result = subprocess.run(
            ["gpioinfo", chip],
            capture_output=True,
            text=True,
            check=True
        )
    except FileNotFoundError:
        print("gpioinfo not found. Install it with: sudo apt install gpiod")
        return {}
    except subprocess.CalledProcessError as e:
        print(f"gpioinfo failed: {e.stderr}")
        return {}

    status = {}
    # Example line: line  17:     "GPIO17"   "some-consumer"   output   active-high [used]
    # Or:          line  27:     "GPIO27"   unused   input   active-high
    pattern = re.compile(
        r'line\s+(\d+):\s+"[^"]*"\s+(\S+)\s+'
    )

    for line in result.stdout.splitlines():
        match = pattern.search(line)
        if match:
            pin = int(match.group(1))
            consumer = match.group(2)
            occupied = consumer != "unused"
            status[pin] = (occupied, consumer if occupied else None)

    return status


def is_pin_free(pin, chip="gpiochip0"):
    """Check whether a single pin is free."""
    status = check_gpio_status(chip)
    if pin not in status:
        return None  # Pin does not exist
    occupied, consumer = status[pin]
    if occupied:
        print(f"GPIO {pin} is OCCUPIED by: {consumer}")
        return False
    else:
        print(f"GPIO {pin} is FREE")
        return True


# Usage example
if __name__ == "__main__":
    # Check all pins
    all_status = check_gpio_status()
    print("Occupied pins:")
    for pin, (occupied, consumer) in sorted(all_status.items()):
        if occupied:
            print(f"  GPIO {pin}: {consumer}")

    print("\nFree pins:")
    free_pins = [pin for pin, (occupied, _) in all_status.items() if not occupied]
    print(f"  {free_pins}")

    # Check a single pin
    is_pin_free(17)