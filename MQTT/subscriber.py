import paho.mqtt.client as mqtt
import json

BROKER = "192.168.1.4"
PORT = 1884
CLIENT_ID = "pisubcriber01"
TOPIC = "raspberrypi/sensors/temperature/#"

def on_connect(client, userdata, flags, rc):
    print(f"Connected with result code {rc}")
    client.subscribe(TOPIC, qos=1)

def on_message(client, userdata, msg):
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

client = mqtt.Client(client_id=CLIENT_ID)
client.on_connect = on_connect
client.on_message = on_message
client.connect(BROKER, PORT, keepalive=60)

print("Listening for commands. Press Ctrl+C to exit.")
client.loop_forever()
