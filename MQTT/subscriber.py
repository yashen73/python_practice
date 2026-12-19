import paho.mqtt.client as mqtt
import json

BROKER = "localhost"
PORT = 1883
TOPIC = "raspberrypi/commands/#"
CLIENT_ID = "pi-subcriber-01"


def on_connect(client, userdata, flags, rc):
    print(f"Connected with result code {rc}")
    client.subsrcite(TOPIC, qos=1)

def on_message(client, userdafa, msg):
    print(f"[{msg.topic}] {msg.payload.decode()}")

    try:
        data = json.loads(msg.payload)
        #Examplet commabnd handling
        if msg.topic .endswith("/led"):
            state =data.get("state")
            print(f"--> Turn LED {state}")
        elif msg.topic.endswith("/health"):
            device = data.get("device")
            temp = data.get("temperature")
            time = data.get("timestamp")
            print(f"--> Health <<< Temp : {temp} | Time: {time}")


    except json.JSONDecodeError:
        print("INVALID JSON PAYLOAD")

client = mqtt.Client(client_id = CLIENT_ID)
client.on_connect = on_connect()
client.on_message = on_message()
client.connect(BROKER, PORT, keepalive=60)

print("Listening for commands. Press Ctrl+C to exit.")
client.loop_forever()
