"""
AUTO CLICKER & KEY PRESSER
Press F6 to START/STOP the automation
"""

from pynput import keyboard, mouse
from pynput.keyboard import Key, Controller as KeyboardController
from pynput.mouse import Button, Controller as MouseController
import time
import threading

# ========================================
# CONFIGURATION - EDIT THESE VALUES
# ========================================

# Which key to press automatically (examples: 'a', 'space', 'w', 's', 'd')
KEY_TO_PRESS = 'e'

# Time between keyboard presses (in seconds)
KEYBOARD_INTERVAL = 1.0  # Press key every 1 second

# Time between mouse clicks (in seconds)
MOUSE_INTERVAL = 1.0  # Click every 0.5 seconds

# Which mouse button to click ('left' or 'right')
MOUSE_BUTTON = 'left'

# ========================================
# DON'T EDIT BELOW UNLESS YOU KNOW WHAT YOU'RE DOING
# ========================================

# Setup controllers
keyboard_controller = KeyboardController()
mouse_controller = MouseController()

# State variables
running = False
keyboard_thread = None
mouse_thread = None

def press_keyboard():
    """Continuously presses the specified key"""
    global running
    while running:
        try:
            # Press the key
            keyboard_controller.press(KEY_TO_PRESS)
            keyboard_controller.release(KEY_TO_PRESS)
            print(f"Pressed key: {KEY_TO_PRESS}")
            time.sleep(KEYBOARD_INTERVAL)
        except:
            pass

def click_mouse():
    """Continuously clicks the mouse"""
    global running
    button = Button.left if MOUSE_BUTTON == 'left' else Button.right
    
    while running:
        try:
            # Click the mouse
            mouse_controller.click(button, 1)
            print(f"Clicked {MOUSE_BUTTON} mouse button")
            time.sleep(MOUSE_INTERVAL)
        except:
            pass

def on_press(key):
    """Handles hotkey press (F6 to start/stop)"""
    global running, keyboard_thread, mouse_thread
    
    try:
        # Check if F6 was pressed
        if key == keyboard.Key.f6:
            if not running:
                # Start the automation
                running = True
                print("\n✓ AUTOMATION STARTED! Press F6 again to stop.\n")
                
                # Start keyboard thread
                keyboard_thread = threading.Thread(target=press_keyboard)
                keyboard_thread.daemon = True
                keyboard_thread.start()
                
                # Start mouse thread
                mouse_thread = threading.Thread(target=click_mouse)
                mouse_thread.daemon = True
                mouse_thread.start()
            else:
                # Stop the automation
                running = False
                print("\n✗ AUTOMATION STOPPED!\n")
                time.sleep(0.5)  # Give threads time to finish
    except:
        pass

def main():
    """Main function"""
    print("=" * 50)
    print("AUTO CLICKER & KEY PRESSER")
    print("=" * 50)
    print(f"\nSettings:")
    print(f"  Key to press: {KEY_TO_PRESS}")
    print(f"  Keyboard interval: {KEYBOARD_INTERVAL} seconds")
    print(f"  Mouse click: {MOUSE_BUTTON} button")
    print(f"  Mouse interval: {MOUSE_INTERVAL} seconds")
    print("\nPress F6 to START the automation")
    print("Press F6 again to STOP")
    print("\nListening for F6...\n")
    
    # Start listening for hotkey
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()

if __name__ == "__main__":
    main()