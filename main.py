from mido import MidiFile, tick2second

from arduino_code import ArduinoCode
from buzzer import Buzzer
from lights import Lights
from piezo_orchestra import PiezoOrchestra

mid = MidiFile("/Users/boberchik342/Downloads/UT-Megalovania.mid")

current_time = 0

stats = {"important notes on": 0}

code = ArduinoCode()

buzzers = [
    Buzzer(0, code, 5, stats),
    Buzzer(1, code, 5, stats),
    Buzzer(2, code, 5, stats),
]

lights = Lights([5, 6], code)

orchestra = PiezoOrchestra(buzzers)

def pitch_multiplier(note):
    if note < 45:
        return 0.7   # bass
    elif note < 70:
        return 1.6   # melody
    else:
        return 0.3   # high

tempo = 500000

events = []
notes = {}

for msg in mid:
    current_time += msg.time * 1000

    if msg.type == "note_on" and msg.velocity > 0:
        note = notes.pop(msg.note, None)
        if note is not None:
            note["length"] = current_time - note["time"]
        new_note = {"type": "note_on", "note": msg.note, "time": current_time, "length": 100, "velocity": msg.velocity}
        events.append(new_note)
        notes[msg.note] = new_note

    elif msg.type == "note_off" or (msg.type == "note_on" and msg.velocity == 0):
        note = notes.pop(msg.note, None)
        if note is not None:
            note["length"] = current_time - note["time"]
        events.append({"type": "note_off", "time": current_time, "note": msg.note})

for event in events:
    if event["type"] == "note_on":
        if event["note"] > 75 or event["length"] > 3000:
            # print("\nignored note")
            continue
        priority = event["velocity"] * pitch_multiplier(event["note"])
        if priority < 20:
            continue
        # if event["note"] > 65:
            # print("\nclamped")
        orchestra.play_note(min(event["note"], 65), priority, event["time"])

    elif event["type"] == "note_off":
        if event["note"] > 65:
            continue
        orchestra.stop_note(event["note"], event["time"])
    lights.set_light_amount(stats["important notes on"] // 2)