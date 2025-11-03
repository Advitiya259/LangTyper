from pynput import keyboard

pressed_keys = set()

text = ""

accents = {
    "'": False,
    ";": False, # Double accent acute
    ",": False,
    "`": False,
    ":": False,
    "^": False,
    "e": False,
    "f": False, # ǽ
    "/": False,
    "-": False,
    "t": False
}

oldNorse = {
    'a': {"'":'á', 'e': 'æ', 'f': 'ǽ'},
    'A': {"'":'Á', 'e': 'Æ', 'f': 'Ǽ'},
    'd': {'-': 'ð', 't': 'þ'},
    'D': {'-': 'Ð', 't': 'Þ'},
    'e': {"'": 'é'},
    'E': {"'": 'É'},
    'i': {"'": 'í'},
    'I': {"'": 'Í'},
    'o': {"'": 'ó', 'e': 'œ', '/': 'ø', ',': 'ǫ'},
    'O': {"'": 'Ó', 'e': 'Œ', '/': 'Ø', ',': 'Ǫ'},
    'u': {"'": 'ú'},
    'U': {"'": 'Ú'},
    'y': {"'": 'ý'},
    'Y': {"'": 'Ý'},
}

script = oldNorse
accentToggleKey = keyboard.Key.ctrl
lineToggleKey = keyboard.Key.enter

def accent_key(keyc):
    global text
    try:
        if keyc.isalpha():  # If key is a letter
            ac = True # Accent Clearance
            if keyc in accents.keys():
                if accents[keyc]:
                    ac = False

            if ac: #check if aplha is an accent (accent clearance)
                for k,v in accents.items():
                    if keyc in script.keys(): #check if script supports the key
                        if v and (k in script[keyc].keys()): #check if key supports the accent
                            text += script[keyc][k]
                            return
                        
    except AttributeError:
        pass
    
    if type(keyc)==str: 
        text += keyc

def on_press(key):
    pressed_keys.add(key)
    if hasattr(key, 'char'):
        keyc = key.char
    else:
        keyc = key
        
    if key and (accentToggleKey in pressed_keys):
        if (keyc in accents.keys()):
            accents[keyc] = True
            return # Accent selected, do not type the accent char.
        
    accent_key(keyc)

    if not (accentToggleKey in pressed_keys):
        for i in accents.keys():
            accents[i] = False

    print("$$"+text)

def on_release(key):
    global text

    pressed_keys.discard(key)

    if key == keyboard.Key.space:
        text+=" "

    if key == lineToggleKey:
        with open('out.txt', 'a') as f:
            f.write(text+"\n")
        text = ""

    if key == keyboard.Key.backspace:
        text = text[:-1]

    if key == keyboard.Key.esc:
        with open('out.txt', 'a') as f:
            f.write(text+"\n")
        return False

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()

