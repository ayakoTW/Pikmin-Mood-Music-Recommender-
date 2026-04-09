pikmin_mapping = {
    "red": {
        "emotions": ["angry", "intense"],
        "genres": ["rock", "metal"]
    },
    "yellow": {
        "emotions": ["happy", "energetic"],
        "genres": ["pop", "hiphop"]
    },
    "blue": {
        "emotions": ["sad", "melancholic"],
        "genres": ["r&b", "ballad"]
    },
    "white": {
        "emotions": ["calm", "peaceful"],
        "genres": ["acoustic", "folk"]
    },
    "purple": {
        "emotions": ["stressed", "overwhelmed"],
        "genres": ["lo-fi", "instremental"]
    },
    "rock": {
        "emotions": ["confident", "powerful"],
        "genres": ["rap", "electronic"]
    },
    "winged": {
        "emotions": ["relaxed", "light"],
        "genres": ["jazz", "soft pop"]
    },
    "ice": {
        "emotions": ["neutral", "reflective"],
        "genres": ["indie", "soul"]
    }
}

def match_pikmin(user_emotion):
    for pikmin, data in pikmin_mapping.items():
        if user_emotion in data["emotions"]:
            return pikmin, data["genres"]
    return "ice", ["indie"]