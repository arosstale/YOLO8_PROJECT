"""
Gesture to Message Mapping
Maps gesture classes to patient assistance messages
"""

GESTURE_DATA = {
    0: {
        "name": "EMERGENCY/PAIN",
        "message": "🚨 EMERGENCY / PAIN 🚨\nPatient needs immediate assistance"
    },
    1: {
        "name": "Need Water",
        "message": "💧 I NEED WATER\nPlease bring water"
    },
    2: {
        "name": "Need Restroom",
        "message": "🚽 I WANT TO GO TO RESTROOM\nAssistance required"
    },
    3: {
        "name": "Need Food",
        "message": "🍽️ I NEED FOOD\nPatient is hungry"
    },
    4: {
        "name": "Need Bath",
        "message": "🛁 I NEED BATH\nBathing assistance required"
    },
    5: {
        "name": "Change Dress",
        "message": "👕 I NEED TO CHANGE DRESS\nClothing change needed"
    }
}


def get_gesture_name(class_id):
    return GESTURE_DATA.get(class_id, {}).get("name", "Unknown")


def get_message(class_id):
    return GESTURE_DATA.get(class_id, {}).get("message", "Unknown gesture")