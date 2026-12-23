import gpio;
import cpu_details as cpu

def excute_question(params):
    if params.question == "check GPIO availability":
        return gpio.check_gpio_status()
    elif params.question == 'check any GPIO availability':
        return gpio.is_pin_free(params.pin)
    elif params.question == "get health":
        return cpu.get_health()