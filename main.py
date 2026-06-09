import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = 'hide' # hides the welcome message pygame prints in console
import pygame
from pynput import keyboard # The library that allows us to hook into Windows and listen to keyboard events globally.
import random
import time
import sys

pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=64)
pygame.init()
pygame.mixer.init()
pygame.mixer.set_num_channels(32)
"""
pre_init(..., buffer=64): By default, audio libraries process sound in large "chunks" (buffers) to prevent stuttering, but this causes a tiny delay. By forcing the buffer down to 64 samples, we tell the computer to process the audio almost instantaneously.
set_num_channels(32): A "channel" is an audio track. If we only had 1 channel, typing a second key would instantly cut off the sound of the first key. By giving it 32 channels, you can smash your hand on the keyboard and all 32 sounds will play over each other perfectly.
"""

# Check if sounds exist
if not os.path.exists("sounds/key1.wav"):
    print("Error: Sound files not found in 'sounds/' directory.")
    sys.exit(1)

# Load sounds into memory
"""
we use pygame.mixer.Sound() to load the .wav files directly into your computer's RAM (memory). Reading files from a hard drive takes milliseconds; reading from RAM is practically instant. We store them in a dictionary so they are easy to look up.

"""
sounds = {
    'keys': [
        pygame.mixer.Sound('sounds/key1.wav'),
        pygame.mixer.Sound('sounds/key2.wav'),
        pygame.mixer.Sound('sounds/key3.wav'),
    ],
    'space': pygame.mixer.Sound('sounds/space.wav'),
    'enter': pygame.mixer.Sound('sounds/enter.wav')
}

enabled = True
pressed_keys = set()

# 1. Define our toggle function
def toggle_sounds():
    global enabled
    enabled = not enabled
    state = "ON" if enabled else "OFF"
    print(f"[*] Mechanical Keyboard sounds toggled {state}")

# Set up a dedicated background listener JUST for the hotkey
#GlobalHotKeys: This tells pynput to spin up a background thread that only looks for Ctrl + Alt + M. When it sees it, it runs our toggle_sounds() function, flipping the enabled switch.
hotkey_listener = keyboard.GlobalHotKeys({
    '<ctrl>+<alt>+m': toggle_sounds
})
hotkey_listener.start()

def on_press(key):
    global enabled, pressed_keys
    
    # Anti-repeater
    if key in pressed_keys: 
        return
    pressed_keys.add(key)

    # Off    
    if not enabled:
        return

    # Play sound
    if key == keyboard.Key.space:
        sounds['space'].play()
    elif key == keyboard.Key.enter:
        sounds['enter'].play()
    else:
        random.choice(sounds['keys']).play()

def on_release(key):
    global pressed_keys
    if key in pressed_keys:
        pressed_keys.remove(key)

# Start the main keyboard listener
listener = keyboard.Listener(on_press=on_press, on_release=on_release)
listener.start()

print("=============================================")
print(" Mechanical Keyboard Simulator is RUNNING! ")
print("=============================================")
print(" -> Press Ctrl + Alt + M at any time to toggle sounds ON/OFF.")
print(" -> Press Ctrl + C in this window to quit.")
print("=============================================")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    #Whenever you are in a terminal and press Ctrl + C, the operating system sends a "Kill" signal to Python. Python translates that signal into a KeyboardInterrupt error. If you don't catch it with try/except, the program instantly dies.
    print("\nExiting Simulator...")
    pygame.quit()

