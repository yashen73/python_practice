import paho.mqtt.client as mqtt
import json
import publisher_question as question_lab

from torch.xpu import device_of

BROKER = "127.0.0.1"
PORT = 1883
CLIENT_ID = "pisubcriber01"
TOPIC = "raspberrypi/sensors/#"


def on_connect(client, userdata, flags,  reason_code, properties):
    print(f"Connected with result code {reason_code}")
    client.subscribe(TOPIC, qos=1)

def on_message(client, userdata, msg):


    try:
        data = json.loads(msg.payload)
        #Examplet commabnd handling
        if msg.topic.endswith("/led"):
            state =data.get("state")
            print(f"--> Turn LED {state}")
        elif msg.topic.endswith("/health"):
            device = data.get("device")
            temp = data.get("temperature")
            time = data.get("timestamp")
            print(f"--> Health <<< Temp : {temp} | Time: {time}")
        elif msg.topic.endswith("/temperature"):
            device = data.get("device")
            temp = data.get("temperature_c")
            time = data.get("timestamp")
            print(f" --> {device} > {temp} > {time}")
        elif msg.topic.endswith("/question"):
            incoming_payload = data.get('question')
            print(f" --> {incoming_payload}")


    except json.JSONDecodeError:
        print("INVALID JSON PAYLOAD")

client = mqtt.Client(
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2, client_id=CLIENT_ID)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT, keepalive=60)

print("Listening for commands. Press Ctrl+C to exit.")
client.loop_forever()
