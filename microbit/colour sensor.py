import time
light = 0
red = 0
green = 0
blue = 0
I2C_LCD1602.lcd_init(0)
def update_sensor_data():
    """Reads color and light data from Envirobit and displays it on the LCD."""
    global blue, green, red, light
    blue = envirobit.get_blue()
    green = envirobit.get_green()
    red = envirobit.get_red()
    light = envirobit.get_light()
    I2C_LCD1602.show_string("R:", 0, 0)
    I2C_LCD1602.show_number(red, 2, 0)
    I2C_LCD1602.show_string("G:", 0, 1)
    I2C_LCD1602.show_number(green, 2, 1)
    I2C_LCD1602.show_string("B:", 6, 0)
    I2C_LCD1602.show_number(blue, 8, 0)
    I2C_LCD1602.show_string("L:", 6, 1)
    I2C_LCD1602.show_number(light, 8, 1)
    time.sleep(1)
    I2C_LCD1602.clear()
if __name__ == "__main__":
    while True:
        update_sensor_data()