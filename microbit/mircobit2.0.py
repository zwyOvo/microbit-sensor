import time
# Importing the micro:bit library to read button presses and control the 5x5 LED display
from microbit import button_a, display, Image

# Global variables to hold the sensor data
light = 0
red = 0
green = 0
blue = 0

# Initialize the 1602 LCD screen (0 is the standard I2C address configuration)
I2C_LCD1602.lcd_init(0)

def read_and_log(elapsed_seconds):
    """
    This function reads data from the Envirobit sensor,
    updates the LCD display screen, and sends the numbers to your laptop.
    """
    global blue, green, red, light
    
    # 1. Fetch current readings from the Pimoroni Envirobit color/light sensor
    blue = envirobit.get_blue()
    green = envirobit.get_green()
    red = envirobit.get_red()
    light = envirobit.get_light()
    
    # 2. Display the live data on the LCD Screen
    # Row 0 (Top line): Show Red and Blue values side by side
    I2C_LCD1602.show_string("R:", 0, 0)
    I2C_LCD1602.show_number(red, 2, 0)
    I2C_LCD1602.show_string("B:", 6, 0)
    I2C_LCD1602.show_number(blue, 8, 0)
    
    # Row 1 (Bottom line): Show how many seconds have passed in the experiment
    I2C_LCD1602.show_string("Secs:", 0, 1)
    I2C_LCD1602.show_number(elapsed_seconds, 6, 1)
    
    # 3. Stream data to your computer over the USB cable in CSV (Comma-Separated) format
    # The 'f' before the string allows us to insert variables inside curly braces {}
    print(f"{elapsed_seconds},{red},{green},{blue},{light}")

if __name__ == "__main__":
    # Display a visual prompt (West arrow) on the micro:bit pointing toward Button A
    display.show(Image.ARROW_W) 
    
    # PHASE 1: THE START TRIGGER
    # This loop repeats endlessly until Button A is actually pressed
    while not button_a.is_pressed():
        time.sleep(0.1) # Small 0.1-second delay to keep the micro:bit from freezing while waiting
        
    # Once Button A is pressed, the code breaks out of the while loop above and moves here:
    display.show(Image.CHESSBOARD) # Change micro:bit grid to a chessboard pattern to signal "Recording!"
    I2C_LCD1602.clear()           # Wipe the LCD screen clean for fresh numbers
    
    # PHASE 2: INITIALIZING THE SPREADSHEET
    # Print the very first line over USB. Excel uses this to label your spreadsheet columns.
    print("Time_Seconds,Red,Green,Blue,Light")
    
    # Set up the experiment timeline variables
    total_duration = 180  # Total experiment runtime (3 minutes = 180 seconds)
    interval = 15         # How often to take a sample (15 seconds)
    elapsed = 0           # Counter tracking how much time has passed
    
    # Take an immediate baseline reading at the exact start (0 seconds)
    read_and_log(elapsed)
    
    # PHASE 3: THE TIMER LOOP
    # Keep looping as long as our elapsed time is strictly less than 180 seconds
    while elapsed < total_duration:
        time.sleep(interval)  # Freeze the program and wait for 15 seconds
        elapsed += interval   # Add 15 seconds to our time tracker clock
        
        I2C_LCD1602.clear()   # Clear the old data off the LCD screen
        read_and_log(elapsed) # Run our function to collect, display, and send the new data
        
    # PHASE 4: EXPERIMENT COMPLETE
    display.show(Image.YES)              # Show a checkmark on the micro:bit matrix
    I2C_LCD1602.clear()                  # Clear LCD screen
    I2C_LCD1602.show_string("Done!", 0, 0) # Print "Done!" so you know it's safe to unplug or download logs