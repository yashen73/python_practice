import paho.mqtt.client as mqtt
import time
import json
from datetime import datetime
import publisher_question as question_lab

from sympy.physics.vector.printing import params

import cpu_details as cpu

BROKER = "192.168.1.3"        # or IP of your MQTT broker
PORT = 1883
CLIENT_ID = "dietpi-01"
TOPIC = f"raspberrypi/{CLIENT_ID}"

cases = [
    {"no": "0", "case": "get health"},
    {"no": "1", "case": "check GPIO availability"},
    {"no": "2", "case": "check any GPIO availability"}
]

def read_cpu_temp():
    try:
        with open("/sys/class/thermal/thermal_zone0/temp", "r") as f:
            return float(f.read()) / 1000.0
    except FileNotFoundError:
        return None

def on_connect(client, userdata, flags, rc):
    print(f"Connected with result code {rc}")
    client.publish("raspberrypi/status", "online", retain=True)
    client.subscribe(f"home/question/{CLIENT_ID}/", qos = 1)

client = mqtt.Client(client_id=CLIENT_ID)
client.on_connect = on_connect
client.connect(BROKER, PORT, keepalive=60)
client.loop_start()

def on_message(client, userdata, msg):
    payload = msg.payload.decode().lower()
    payload_json = json.load(payload)
    if msg.topic.endswith("/question"):
        try :
            result = question_lab.excute_question(payload_json)
        except:
            print("questioning is failed....")
            client.publish("")

try:
    while True:
        for q in cases:
            print(q["no"], " ", q["case"])

        x = input("Please enter the relevant no action you need : ")
        case = [q for q in cases if q["case"] == x]

        result = question_lab.excute_question(case)

        for q in cases:
            print(q["no"], " ", q["case"])

        x = input("Plese enter the relevant no action you need : ")
        case = [q for q in cases if q["case"] == x]

        temp = cpu.read_cpu_temp()
        payload = json.dumps({
            "device": CLIENT_ID,
            "question": case,
            "timestamp": datetime.utcnow().isoformat()
        })

        result = client.publish(TOPIC + "/question", payload, qos=1)

        print(f"Published: {payload}  (rc={result.rc})")
        time.sleep(5)
except KeyboardInterrupt:
    print("Stopping...")
finally:
    client.publish("raspberrypi/status", "offline", retain=True)
    client.loop_stop()
    client.disconnect()