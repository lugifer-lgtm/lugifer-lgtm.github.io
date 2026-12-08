from machine import Pin, I2C
import time
import ntptime
import wifi
import server
from lcd_api import LcdApi
from machine_i2c_lcd import I2cLcd

IST_OFFSET = 5 * 3600 + 30 * 60

i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=400000)
lcd = I2cLcd(i2c, 0x27, 2, 16)

buzzer = Pin(15, Pin.OUT)
buzzer.off()

stop_btn = Pin(18, Pin.IN, Pin.PULL_UP)
snooze_btn = Pin(19, Pin.IN, Pin.PULL_UP)

alarm = "07:30"
snooze_until = 0
triggered = False

def now():
    return time.localtime(time.time() + IST_OFFSET)

def handle(cmd):
    global alarm, snooze_until, triggered

    if cmd.startswith("set_alarm "):
        alarm = cmd.split(" ")[1]
        snooze_until = 0
        triggered = False
        return alarm

    if cmd == "get_alarm":
        return alarm

    if cmd == "clear_alarm":
        alarm = "None"
        snooze_until = 0
        triggered = False
        buzzer.off()
        return alarm

    return "unknown command"

ip = wifi.connect("Praveen's OnePlus 9R", "podapatti")
lcd.clear()
lcd.putstr(ip)
time.sleep(3)

ntptime.settime()
server.start(5000)

last_screen = ""

while True:
    for address, text in server.receive():
        reply = handle(text)
        server.reply(address, reply)

    year, month, day, hour, minute, second, weekday, yearday = now()
    t = "{:02d}:{:02d}:{:02d}".format(hour, minute, second)
    screen = t + "\nAlarm: " + alarm

    if screen != last_screen:
        lcd.clear()
        lcd.putstr(screen)
        last_screen = screen

    hm = "{:02d}:{:02d}".format(hour, minute)

    if hm != alarm:
        triggered = False

    if hm == alarm:
        if triggered == False:
            buzzer.on()
            triggered = True

    if stop_btn.value() == 0:
        buzzer.off()
        snooze_until = 0

    if snooze_btn.value() == 0:
        if buzzer.value() == 1:
            buzzer.off()
            snooze_until = time.time() + 30

    if snooze_until > 0:
        if time.time() >= snooze_until:
            buzzer.on()
            snooze_until = 0

    time.sleep(0.1)