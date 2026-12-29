# =============================================================================
# Hola Smart HS1000 House Code - Combined File
# Target board : BBC micro:bit V2
# Language     : MakeCode Python (the Python view inside makecode.microbit.org)
# Version      : 1.12.1
#
# VERSION RULES
#   First number  : only changes when the project owner says so
#   Second number : relatively major change (e.g. combining two files)
#   Third number  : small change or bug fix
#
# VERSION LOG (short form - full log lives in the Google Doc changelog)
#   1.0.0 - Added a name to the file
#   1.1.0 - Added first source: "Initialize the servo" (servo on pin 1 -> 180)
#   1.1.1 - Removed the empty forever loop that was left in by accident
#   1.2.0 - Converted from MicroPython to MakeCode Python so the file works
#           in MakeCode. The servo code is now the original MakeCode command.
#   1.2.1 - Added a .mkcd project file for drag and drop into MakeCode.
#           Removed out-of-date board and Python-view steps from HOW TO USE.
#   1.3.0 - Combined in the second source: "10Bluetooth Smart Home"
#           (the smart home sections). Converted from MakeCode blocks/TypeScript to
#           MakeCode Python. The .mkcd now loads the extensions it needs.
#   1.3.1 - Bluetooth fix: the listening loop now stops when the phone
#           disconnects (it used to keep running).
#   1.4.0 - Combined in the third source: "9Bluetooth APP Control LED"
#           (a simple Bluetooth light controller).
#   1.5.0 - Combined in the fourth source: "8Smart Password Door"
#           (a stand-alone password door).
#   1.5.1 - Reorganized the sections into a more logical order and renumbered
#           them (see the KEY below). No change to what the code does.
#   1.6.0 - Combined in the fifth source: "7Smart Decibel Meter"
#           (Section 10, a stand-alone sound level meter).
#   1.6.1 - Decibel meter fix: readings of exactly 85 or 170 now count as
#           Medium and High (they used to match nothing).
#   1.6.2 - Added a note to Section 10 explaining that the sound level is
#           not real decibels.
#   1.7.0 - Combined in the sixth source: "6Smart Doorbell" (a stand-alone
#           doorbell, now Section 9). The sensor loop is now Section 10
#           and the decibel meter Section 11 (earlier notes above use the
#           old numbers).
#   1.8.0 - Combined in the seventh source: "5Smart Anti-theft Alarm"
#           (Section 12, a stand-alone alarm).
#   1.9.0 - Combined in the eighth source: "4Smart Temperature Control Fan"
#           (Section 13, a stand-alone temperature fan).
#   1.10.0 - Combined in the ninth source: "3Sound Control Light for
#           Christmas" (Section 14, a stand-alone sound-activated light).
#   1.11.0 - Combined in the tenth source: "2Smart Infrared Alarming
#           System" (Section 15, a stand-alone infrared motion alarm).
#
#   1.12.0 - Combined in the last source: "1Countdown to Christmas" (now
#           Section 10). Reorganized ALL sections into groups ("slots") and
#           renumbered them, and added the KEY below showing what can run
#           together. All stand-alone sections now beat the main smart home
#           in the same way. Section numbers in the log above are the numbers
#           at the time.
#   1.12.1 - Fixes for the odd things found in the original code: separate
#           window and door servo settings; sensor modes now switch each
#           other off; the Bluetooth tune plays in the background so "b"
#           can stop it; the OLED is cleared before each message in the
#           alarm, meter and doorbell loops; doorbell button B changes the
#           door once per press; one shared fan setting for Sections 5 and
#           13; shared pin settings for the alarm and infrared sensors; one
#           warm white; one serial speed; removed the unused count_down.
#
# HOW TO USE
#   1. Go to makecode.microbit.org and drag the .mkcd file onto the editor.
#      It opens on micro:bit V2 in the Python view automatically.
#   2. Every section below starts with a True/False switch.
#      True  = that section runs.
#      False = that section is skipped.
#   3. Read the KEY just below to see which sections can run together.
#
# NOTE: MakeCode already knows about pins, the display, buttons and so on,
# so unlike regular MicroPython there is no "import" line at the top.
# Comments (lines starting with #) are ignored by the micro:bit.
# =============================================================================


# =============================================================================
# KEY - WHAT CAN RUN TOGETHER AND WHAT CAN'T
#
# Every section has a True/False switch (ENABLE_...) at the top of the
# section. The sections are sorted into "slots" by the job they do:
#
#   SLOT A  START-UP        Sections 1-2     (leave ON)
#   SLOT B  HELPERS         Sections 3-4     (leave ON)
#   SLOT C  BLUETOOTH       Sections 5-6     only ONE of these runs
#   SLOT D  BUTTONS + LOGO  Sections 7-8     only ONE of these runs
#   SLOT E  FOREVER LOOP    Sections 9-16    only ONE of these runs
#
# THE RULES
#   1. Sections in different slots CAN run together.
#   2. In slots C, D and E only ONE section runs. Sections 5, 7 and 9 are the
#      full smart home program and are ON by default. Every other section in
#      those slots is a stand-alone program and is OFF by default.
#   3. Switch a stand-alone section to True and it automatically takes over
#      its slot. You do NOT need to switch the full one off.
#   4. If you switch on two stand-alone sections in the same slot, the LOWER
#      number wins and the other one is ignored.
#   5. Section 15 (doorbell) is special: it uses buttons A and B as well as the
#      forever loop. If it wins the forever loop, it also takes slot D, and
#      Sections 7 and 8 are ignored.
#   6. Two sections can share hardware even in different slots (see the
#      table). They still run, but they can overwrite each other's screen or
#      lights, so the result can look confusing. Check the table first.
#
# WHAT NEEDS WHAT
#   - Sections 4, 5, 7 and 9 need Section 2 (setup) to be ON.
#   - Section 5 also uses Sections 3 and 4. Section 10 needs Section 3.
#   - Sections 6, 8 and 11 to 16 can run on their own: if Section 2 is off,
#     they set up the screen and lights they need themselves.
#
# GOOD COMBINATIONS
#   - Everything as delivered: the full smart home (1, 2, 3, 4, 5, 7, 9).
#   - Sections 6 + 8: Bluetooth light control plus the password door. They
#     use different hardware, so they do not interfere.
#
# TABLE: ON/off is the default. "x" = uses that hardware. Two sections with
# an x in the same column share that hardware.
#   OLED = OLED screen        Big = 12-light strip (pin 8)
#   Small = 4-light strip (pin 9)       Servo = servo on pin 1
#   Fan = fan pins 12 and 13  Btns = buttons A, B and the touch logo
#   BT = Bluetooth            Sound = speaker
#
#   Sec  Name                    Slot  Default OLED  Big   Small Servo Fan   Btns  BT    Sound
#   1    Servo start-up          A     ON      .     .     .     x     .     .     .     .
#   2    Smart home setup        A     ON      x     x     x     .     .     .     .     .
#   3    Jingle Bells            B     ON      .     .     .     .     .     .     .     x
#   4    Mode helpers            B     ON      x     x     x     .     .     .     .     .
#   5    Bluetooth control       C     ON      x     x     x     x     x     .     x     x
#   6    Bluetooth LED only      C     off     .     .     x     .     .     .     x     .
#   7    Password door           D     ON      x     .     .     x     .     x     .     .
#   8    Smart password door     D     off     x     .     .     x     .     x     .     .
#   9    Sensor watching (main)  E     ON      x     x     .     .     .     .     .     x
#   10   Countdown to Christmas  E     off     x     x     x     .     .     .     .     x
#   11   Infrared alarm          E     off     x     .     .     .     .     .     .     x
#   12   Sound control light     E     off     .     x     x     .     .     .     .     .
#   13   Temperature fan         E     off     x     .     .     .     x     .     .     .
#   14   Anti-theft alarm        E     off     x     .     x     .     .     .     .     x
#   15   Doorbell                E     off     x     .     .     x     .     x     .     x
#   16   Decibel meter           E     off     x     x     .     .     .     .     .     .
#
# (The micro:bit's own LED screen is also used for small pictures by several
# sections; those are not listed.)
# =============================================================================


# =============================================================================
# SHARED SETTINGS AND VARIABLES (the program's "memory")
# Several sections read and write these, so they are created here, first.
# =============================================================================

# The two light strips. They are created in Section 2 (or by the stand-alone
# section that needs them).
strip: neopixel.Strip = None
strip2: neopixel.Strip = None
# Door password, and what has been typed so far with buttons A and B.
# NOTE: anyone who opens this file can read the password. It is a classroom
# lock, not real security. Change it here (digits 1 and 0 only, because the
# buttons type 1 and 0).
PASSWORD = "1001"
passwd_enter = ""
# 1 while a phone is connected (set back to 0 when it disconnects).
connect = 0
# The last Bluetooth message received.
ble_val = ""
# Set to True to tell the Jingle Bells tune (Section 3) to stop.
jingle_stop = False
# Sensor mode flags: 1 = that sensor is being watched.
db_flag = 0
prevent_flag = 0
alarm_flag = 0

# --- Shared hardware settings ---
# Warm white light colour (red, green, blue, each 0 to 255).
WARM_WHITE_R = 255
WARM_WHITE_G = 198
WARM_WHITE_B = 187
# The alarm sensor on pin 5. The smart home (Section 9) calls it the gas
# sensor. The anti-theft lesson (Section 14) reads the same pin but does not
# name the sensor.
ALARM_SENSOR_PIN = DigitalPin.P5
# The human body infrared sensor on pin 2 (Sections 9 and 11).
INFRARED_SENSOR_PIN = DigitalPin.P2
# The fan's two motor driver pins (IN+ and IN-), used by Section 5 (commands g
# and h) and Section 13, so the fan always behaves the same way.
FAN_PIN_IN_PLUS = AnalogPin.P12
FAN_PIN_IN_MINUS = AnalogPin.P13
# What is written to the two pins when the fan is ON (0 = off, 1023 = full).
# If the fan spins the wrong way, swap these two numbers.
FAN_ON_PLUS_VALUE = 0
FAN_ON_MINUS_VALUE = 1023


def fan_on():
    pins.analog_write_pin(FAN_PIN_IN_PLUS, FAN_ON_PLUS_VALUE)
    pins.analog_write_pin(FAN_PIN_IN_MINUS, FAN_ON_MINUS_VALUE)


def fan_off():
    pins.analog_write_pin(FAN_PIN_IN_PLUS, 0)
    pins.analog_write_pin(FAN_PIN_IN_MINUS, 0)


def start_serial():
    # Send serial messages over the USB cable at 9600 speed. Every section
    # that needs the serial link uses this, so the speed is always the same.
    serial.redirect(SerialPin.USB_TX, SerialPin.USB_RX, BaudRate.BAUD_RATE9600)


# =============================================================================
# SECTION 1 - INITIALIZE THE SERVO
# Source file : microbit-Initialize_the_servo.hex
# Original code:
#     pins.servo_write_pin(AnalogPin.P1, 180)
#
# What it does: sends a servo signal on pin 1 that tells the servo to move to
# 180 degrees. MakeCode has this command built in, so the original line is
# used as-is. This starts the servo at 180 degrees, the "closed" position the
# other sections use. (The smart home source file had the same line at
# start-up; it is not repeated in Section 2 because this section does it.)
# NOTE: the smart home program has a "window servo" (Bluetooth commands c and
# d) and a "door servo" (password door and doorbell). The original code
# pointed both at pin 1, which cannot work with one servo. They are now two
# separate settings below. Both are still pin 1 until you give the door servo
# its own pin.
# =============================================================================

# ON/OFF SWITCH for this section. Set to False to skip it.
ENABLE_SERVO_INIT = True

# --- Settings for this section ---
# The pin the window servo's signal wire is plugged into (P1).
WINDOW_SERVO_PIN = AnalogPin.P1
# The pin the door servo's signal wire is plugged into (P1 in the original).
# If the door has its own servo, change this to that pin, for example
# AnalogPin.P0.
DOOR_SERVO_PIN = AnalogPin.P1
# Start-up angle in degrees, 0 to 180 (180 = closed).
SERVO_ANGLE = 180
# Window servo angles for Bluetooth commands c and d.
WINDOW_ANGLE_C = 90
WINDOW_ANGLE_D = 180
# Door servo angles (used by Sections 7, 8 and 15).
DOOR_OPEN_ANGLE = 90
DOOR_CLOSED_ANGLE = 180


def section_servo_init():
    # Runs once at start-up. If the switch above is False, do nothing.
    if not ENABLE_SERVO_INIT:
        return
    # Built-in MakeCode command: turn the servo on this pin to this angle.
    pins.servo_write_pin(WINDOW_SERVO_PIN, SERVO_ANGLE)
    # Start the door servo too, unless it is on the same pin.
    if DOOR_SERVO_PIN != WINDOW_SERVO_PIN:
        pins.servo_write_pin(DOOR_SERVO_PIN, SERVO_ANGLE)


# =============================================================================
# SECTION 2 - SMART HOME SETUP
# What it does: runs once at start-up. Sets up the USB serial link, the OLED
# screen, and the two light strips (all turned off).
# =============================================================================

# ON/OFF SWITCH for this section. Set to False to skip it.
ENABLE_SETUP = True

# --- Settings for this section ---
OLED_WIDTH = 128
OLED_HEIGHT = 64
STRIP_PIN = DigitalPin.P8    # Big strip: 12 lights
STRIP_LIGHTS = 12
STRIP2_PIN = DigitalPin.P9   # Small strip: 4 lights
STRIP2_LIGHTS = 4


def section_setup():
    global strip, strip2, passwd_enter
    if not ENABLE_SETUP:
        return
    # Send serial messages over the USB cable (9600 speed).
    start_serial()
    basic.show_icon(IconNames.HOUSE)
    # Start the OLED screen and ask for the password.
    OLED.init(OLED_WIDTH, OLED_HEIGHT)
    OLED.clear()
    basic.pause(100)
    OLED.write_string_new_line("Enter password:")
    # RGB LED strips: create them, then turn them off.
    strip = neopixel.create(STRIP_PIN, STRIP_LIGHTS, NeoPixelMode.RGB)
    strip2 = neopixel.create(STRIP2_PIN, STRIP2_LIGHTS, NeoPixelMode.RGB)
    strip2.set_brightness(255)
    strip.show_color(neopixel.colors(NeoPixelColors.BLACK))
    strip2.show_color(neopixel.colors(NeoPixelColors.BLACK))
    passwd_enter = ""


# =============================================================================
# SECTION 3 - JINGLE BELLS
# What it does: plays the tune Jingle Bells (Section 5 command "a" and
# Section 10 use it).
# Each line plays one note: the number is the pitch, and the beat is how long.
# =============================================================================

# ON/OFF SWITCH for this section. Set to False to skip it.
ENABLE_JINGLE_BELLS = True


def jingle_bells():
    # Stops early if jingle_stop is set to True (Section 5 command "b").
    if not ENABLE_JINGLE_BELLS:
        return
    if jingle_stop:
        return
    music.play(music.tone_playable(330, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(330, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(330, music.beat(BeatFraction.WHOLE)), music.PlaybackMode.UNTIL_DONE)
    basic.pause(100)
    if jingle_stop:
        return
    music.play(music.tone_playable(330, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(330, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(330, music.beat(BeatFraction.WHOLE)), music.PlaybackMode.UNTIL_DONE)
    basic.pause(100)
    if jingle_stop:
        return
    music.play(music.tone_playable(330, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(392, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(262, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(294, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(330, music.beat(BeatFraction.WHOLE)), music.PlaybackMode.UNTIL_DONE)
    basic.pause(200)
    if jingle_stop:
        return
    music.play(music.tone_playable(349, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(349, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(349, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(349, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    basic.pause(100)
    if jingle_stop:
        return
    music.play(music.tone_playable(349, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(330, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(330, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(330, music.beat(BeatFraction.QUARTER)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(330, music.beat(BeatFraction.QUARTER)), music.PlaybackMode.UNTIL_DONE)
    basic.pause(100)
    if jingle_stop:
        return
    music.play(music.tone_playable(392, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(392, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(349, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(294, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
    if jingle_stop:
        return
    music.play(music.tone_playable(262, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)


# =============================================================================
# SECTION 4 - MODE HELPERS (faces, lights, sensors)
# NEEDS: Section 2 (the light strips and OLED must be set up first).
# What it does: three small helpers that look at the last Bluetooth message
# (ble_val) and act on it. Section 5 calls them after every message.
# =============================================================================

# ON/OFF SWITCH for this section. Set to False to skip it.
ENABLE_MODE_HELPERS = True


def face_mode():
    # Letters "0" to "6" show a face or icon on the micro:bit screen.
    if not ENABLE_MODE_HELPERS:
        return
    if ble_val == "1":
        basic.show_icon(IconNames.HAPPY)
    elif ble_val == "2":
        basic.show_icon(IconNames.SAD)
    elif ble_val == "3":
        basic.show_icon(IconNames.ASLEEP)
    elif ble_val == "4":
        basic.show_icon(IconNames.HEART)
    elif ble_val == "5":
        basic.show_icon(IconNames.DUCK)
    elif ble_val == "6":
        basic.show_icon(IconNames.HOUSE)
    elif ble_val == "0":
        basic.clear_screen()


def neopixel_mode():
    # i = rainbow, j = warm white on the small strip, k = both strips off.
    if not ENABLE_MODE_HELPERS:
        return
    if ble_val == "i":
        strip.show_rainbow(1, 360)
    elif ble_val == "j":
        strip2.show_color(neopixel.rgb(WARM_WHITE_R, WARM_WHITE_G, WARM_WHITE_B))
    elif ble_val == "k":
        strip.show_color(neopixel.colors(NeoPixelColors.BLACK))
        strip2.show_color(neopixel.colors(NeoPixelColors.BLACK))


def sensor_mode():
    # o = sound meter, q = gas alarm, r = motion alarm, x = all sensors off.
    # This only sets the flags. Section 9 does the actual watching.
    global db_flag, prevent_flag, alarm_flag
    if not ENABLE_MODE_HELPERS:
        return
    # Choosing one sensor switches the other two off.
    if ble_val == "o":
        OLED.clear()
        db_flag = 1
        prevent_flag = 0
        alarm_flag = 0
    elif ble_val == "q":
        OLED.clear()
        prevent_flag = 1
        db_flag = 0
        alarm_flag = 0
    elif ble_val == "r":
        OLED.clear()
        alarm_flag = 1
        db_flag = 0
        prevent_flag = 0
    elif ble_val == "x":
        db_flag = 0
        alarm_flag = 0
        prevent_flag = 0
        OLED.clear()
        OLED.write_string_new_line("Enter password")


# =============================================================================
# SECTION 5 - BLUETOOTH CONTROL
# NEEDS: Section 2 (setup). Uses Sections 3 and 4 when they are on.
# Source file : microbit-10Bluetooth_Smart_Home.hex (Sections 2 to 5, 7 and 9)
# Extensions the smart home needs (the .mkcd loads them for you): bluetooth,
# microphone, the keyestudio IoT kit (NeoPixel lights), and the SSD1306 OLED.
#
# What it does: a phone app sends single letters over Bluetooth. The micro:bit
# reacts by showing faces, running lights and music, moving the servo, and
# switching sensors on (Section 9 watches them). When a phone disconnects it
# shows an X and stops listening.
#
# Phone commands (each letter ends with # when sent):
#   a = countdown + "Merry Christmas" + lights + Jingle Bells
#   b = stop music and lights, back to "Enter password"
#   c = servo to 90             d = servo to 180
#   g = fan on                  h = fan off
#   i = rainbow lights          j = warm white on small strip   k = lights off
#   1-6 = faces, 0 = clear      o = sound meter on
#   q = gas alarm on            r = motion alarm on     x = all sensors off
#
# SLOT: Bluetooth (choose one: Section 5 or Section 6). If Section 6 is on, it
# takes over Bluetooth and this section is not plugged in.
# =============================================================================

# ON/OFF SWITCH for this section. Set to False to skip it.
ENABLE_BLUETOOTH = True


def on_bluetooth_connected():
    global connect, ble_val, jingle_stop
    basic.show_icon(IconNames.YES)
    connect = 1
    # Keep listening. Each message ends with a # character.
    while connect == 1:
        ble_val = bluetooth.uart_read_until(serial.delimiters(Delimiters.HASH))
        # Echo the message to the USB serial link.
        serial.write_string(ble_val)
        serial.write_line("")
        if ble_val == "a":
            # Countdown 3, 2, 1, then Christmas lights and music.
            basic.show_leds("""
                . # # # .
                . . . # .
                . # # # .
                . . . # .
                . # # # .
                """)
            basic.pause(1000)
            basic.show_leds("""
                . # # # .
                . . . # .
                . # # # .
                . # . . .
                . # # # .
                """)
            basic.pause(1000)
            basic.show_leds("""
                . . # . .
                . # # . .
                . . # . .
                . . # . .
                . # # # .
                """)
            basic.pause(1000)
            basic.clear_screen()
            OLED.clear()
            basic.show_icon(IconNames.HAPPY)
            OLED.write_string("Merry Christmas!")
            strip.show_rainbow(1, 360)
            strip2.show_color(neopixel.rgb(WARM_WHITE_R, WARM_WHITE_G, WARM_WHITE_B))
            # Play the tune in the background, so this loop keeps listening
            # and the "b" command can stop it.
            jingle_stop = False
            control.in_background(jingle_bells)
        elif ble_val == "b":
            # Stop everything and go back to the password screen.
            jingle_stop = True
            basic.show_icon(IconNames.YES)
            OLED.clear()
            OLED.write_string_new_line("Enter password")
            music.stop_all_sounds()
            strip.show_color(neopixel.colors(NeoPixelColors.BLACK))
            strip2.show_color(neopixel.colors(NeoPixelColors.BLACK))
        elif ble_val == "c":
            # Window servo to its first angle (90 degrees).
            pins.servo_write_pin(WINDOW_SERVO_PIN, WINDOW_ANGLE_C)
        elif ble_val == "d":
            # Window servo to its second angle (180 degrees).
            pins.servo_write_pin(WINDOW_SERVO_PIN, WINDOW_ANGLE_D)
        elif ble_val == "g":
            # Fan on (the fan settings are at the top of the file).
            OLED.clear()
            basic.clear_screen()
            basic.pause(100)
            fan_on()
        elif ble_val == "h":
            # Fan off.
            fan_off()
            basic.show_icon(IconNames.HAPPY)
        # After every message, check the faces, lights and sensor commands.
        neopixel_mode()
        face_mode()
        sensor_mode()


def on_bluetooth_disconnected():
    global connect
    # Tell the listening loop above to stop.
    connect = 0
    basic.show_icon(IconNames.NO)


# =============================================================================
# SECTION 6 - BLUETOOTH APP CONTROL LED (SIMPLE VERSION)
# Source file : microbit-9Bluetooth_APP_Control_LED.hex
# NEEDS: nothing if Section 2 is off (it sets up its own serial link and
#        small light strip). If Section 2 is on, it reuses Section 2's setup.
#
# What it does: a smaller, stand-alone Bluetooth controller. Same idea as
# Section 5 but it only controls the small 4-light strip:
#   j = warm white on     k = off
#
# SLOT: Bluetooth (choose one: Section 5 or Section 6). If this switch is
# True, this section takes over Bluetooth and Section 5 is not plugged in.
# It starts OFF because Section 5 already does everything this section does
# (j turns the small strip on; k turns BOTH strips off).
# =============================================================================

# ON/OFF SWITCH for this section. Set to True to use it instead of Section 5.
ENABLE_BLUETOOTH_LED_ONLY = False

# --- Variables for this section ---
# 1 while a phone is connected, and the last message received.
led_connect = 0
led_ble_val = ""


def section_led_setup():
    # Runs once at start-up. Skipped if Section 2 already did this work.
    global strip2
    if not ENABLE_BLUETOOTH_LED_ONLY:
        return
    if ENABLE_SETUP:
        return
    # Send serial messages over the USB cable (9600 speed).
    start_serial()
    # The small light strip (uses the pin and size set in Section 2).
    strip2 = neopixel.create(STRIP2_PIN, STRIP2_LIGHTS, NeoPixelMode.RGB)


def on_led_bluetooth_connected():
    global led_connect, led_ble_val
    basic.show_icon(IconNames.YES)
    led_connect = 1
    # Keep listening. Each message ends with a # character.
    while led_connect == 1:
        led_ble_val = bluetooth.uart_read_until(serial.delimiters(Delimiters.HASH))
        # Echo the message to the USB serial link.
        serial.write_string(led_ble_val)
        serial.write_line("")
        if led_ble_val == "j":
            strip2.show_color(neopixel.rgb(WARM_WHITE_R, WARM_WHITE_G, WARM_WHITE_B))
        elif led_ble_val == "k":
            strip2.show_color(neopixel.colors(NeoPixelColors.BLACK))


def on_led_bluetooth_disconnected():
    global led_connect
    # Tell the listening loop above to stop.
    led_connect = 0
    basic.show_icon(IconNames.NO)


# =============================================================================
# SECTION 7 - PASSWORD DOOR (BUTTONS AND TOUCH LOGO)
# NEEDS: Section 2 (the OLED screen).
# What it does: button A types a 1, button B types a 0. Pressing A and B
# together checks the password. If right, the door servo (pin 1) opens to 90.
# If wrong, it shows an error and clears what was typed. Touching the logo
# closes the door and starts over.
#
# SLOT: Buttons and touch logo (choose one: Section 7 or Section 8). If
# Section 8 is on, or Section 15 (the doorbell) is in charge, it takes over the
# buttons and logo instead and this section is not plugged in.
# =============================================================================

# ON/OFF SWITCH for this section. Set to False to skip it.
ENABLE_PASSWORD_DOOR = True


def on_button_pressed_a():
    global passwd_enter
    OLED.write_string_new_line("1")
    passwd_enter = passwd_enter + "1"


def on_button_pressed_b():
    global passwd_enter
    OLED.write_string_new_line("0")
    passwd_enter = passwd_enter + "0"


def on_button_pressed_ab():
    global passwd_enter
    OLED.clear()
    if passwd_enter == PASSWORD:
        OLED.write_string_new_line("Successful!")
        OLED.new_line()
        OLED.write_string_new_line("Open the door")
        pins.servo_write_pin(DOOR_SERVO_PIN, DOOR_OPEN_ANGLE)
    else:
        OLED.write_string_new_line("Error!")
        OLED.new_line()
        OLED.write_string_new_line("Error again")
        passwd_enter = ""
        basic.pause(1000)
        OLED.clear()
        OLED.write_string_new_line("Enter password:")
        OLED.new_line()
        pins.servo_write_pin(DOOR_SERVO_PIN, DOOR_CLOSED_ANGLE)


def on_logo_pressed():
    global passwd_enter
    OLED.clear()
    OLED.write_string_new_line("Close the door")
    # Door servo back to 180 degrees.
    pins.servo_write_pin(DOOR_SERVO_PIN, DOOR_CLOSED_ANGLE)
    basic.pause(1000)
    passwd_enter = ""
    OLED.clear()
    OLED.write_string_new_line("Enter password")
    OLED.new_line()


# =============================================================================
# SECTION 8 - SMART PASSWORD DOOR (STAND-ALONE VERSION)
# Source file : microbit-8Smart_Password_Door.hex
# NEEDS: nothing if Section 2 is off (it sets up its own OLED screen).
#        If Section 2 is on, it reuses Section 2's OLED setup.
#
# What it does: the same password door as Section 7 (A types 1, B types 0,
# A+B checks the password, touching the logo closes the door), from the
# earlier stand-alone program. Small differences from Section 7: it shows a
# chessboard pattern while waiting, a tick when the password is right, and
# the OLED text is laid out a little differently. It uses the same PASSWORD
# as Section 7 (set above, 1001).
#
# SLOT: Buttons and touch logo (choose one: Section 7 or Section 8). If this
# switch is True, this section takes over the buttons and Section 7 is not
# plugged in. (Section 15, the doorbell, also uses the buttons and beats both
# of them when it is in charge.) It starts OFF because Section 7 already does
# the same job.
# =============================================================================

# ON/OFF SWITCH for this section. Set to True to use it instead of Section 7.
ENABLE_SMART_DOOR_ONLY = False


def section_door_setup():
    # Runs once at start-up. Shows the chessboard pattern. If Section 2 is
    # off, also starts the OLED screen and asks for the password.
    if not ENABLE_SMART_DOOR_ONLY:
        return
    basic.show_icon(IconNames.CHESSBOARD)
    if ENABLE_SETUP:
        return
    OLED.init(128, 64)
    OLED.clear()
    basic.pause(100)
    OLED.write_string("Enter password:")
    OLED.new_line()


def on_door_button_a():
    global passwd_enter
    OLED.write_string("1")
    passwd_enter = passwd_enter + "1"


def on_door_button_b():
    global passwd_enter
    OLED.write_string("0")
    passwd_enter = passwd_enter + "0"


def on_door_button_ab():
    global passwd_enter
    OLED.clear()
    if passwd_enter == PASSWORD:
        basic.show_icon(IconNames.YES)
        OLED.write_string("Successful!")
        OLED.new_line()
        OLED.write_string_new_line("Open the door")
        pins.servo_write_pin(DOOR_SERVO_PIN, DOOR_OPEN_ANGLE)
    else:
        OLED.write_string("Error!")
        OLED.new_line()
        OLED.write_string("Enter again")
        passwd_enter = ""
        basic.pause(1000)
        OLED.clear()
        OLED.write_string("Enter password:")
        OLED.new_line()
        pins.servo_write_pin(DOOR_SERVO_PIN, DOOR_CLOSED_ANGLE)


def on_door_logo_pressed():
    global passwd_enter
    OLED.clear()
    OLED.write_string("Close the door")
    # Door servo back to 180 degrees.
    pins.servo_write_pin(DOOR_SERVO_PIN, DOOR_CLOSED_ANGLE)
    basic.pause(1000)
    passwd_enter = ""
    OLED.clear()
    OLED.write_string("Enter password:")
    OLED.new_line()
    basic.show_icon(IconNames.CHESSBOARD)


# =============================================================================
# SECTION 9 - SENSOR WATCHING (FOREVER LOOP)
# NEEDS: Section 2 (OLED and lights). The flags are set by Section 4.
#
# SLOT: Forever loop (choose one of Sections 9 to 16). If any of Sections 10
# to 16 is on, it takes over the forever loop and this section is not
# plugged in.
#
# What it does: repeats forever and checks whichever sensor was switched on:
#   sound meter (o) - shows the noise level on the OLED
#   gas alarm (q)   - gas sensor on pin 5; alarm sound + red flashing lights
#   motion alarm (r) - infrared body sensor on pin 2; warns and beeps
# =============================================================================

# ON/OFF SWITCH for this section. Set to False to skip it.
ENABLE_SENSOR_LOOP = True


def on_forever():
    if db_flag == 1:
        OLED.clear()
        OLED.write_string("decibel")
        OLED.new_line()
        OLED.write_num_new_line(input.sound_level())
        basic.pause(500)
    elif prevent_flag == 1:
        # Gas sensor module.
        OLED.clear()
        if pins.digital_read_pin(ALARM_SENSOR_PIN) == 1:
            music.play(music.tone_playable(262, music.beat(BeatFraction.WHOLE)), music.PlaybackMode.UNTIL_DONE)
            OLED.write_string_new_line("Alarming")
            strip.show_color(neopixel.colors(NeoPixelColors.RED))
            basic.pause(100)
            strip.show_color(neopixel.colors(NeoPixelColors.BLACK))
            basic.pause(100)
        else:
            strip.show_color(neopixel.colors(NeoPixelColors.BLACK))
            music.stop_melody(MelodyStopOptions.ALL)
            OLED.write_string_new_line("Remaining normal")
            basic.pause(200)
    elif alarm_flag == 1:
        # Human body infrared sensor.
        if pins.digital_read_pin(INFRARED_SENSOR_PIN) == 1:
            OLED.clear()
            OLED.write_string_new_line("Look out! There's someone!")
            music.play(music.tone_playable(262, music.beat(BeatFraction.WHOLE)), music.PlaybackMode.UNTIL_DONE)
        else:
            OLED.clear()
            OLED.write_string_new_line("All goes well.")
            music.stop_melody(MelodyStopOptions.ALL)


# =============================================================================
# SECTION 10 - COUNTDOWN TO CHRISTMAS (STAND-ALONE VERSION)
# Source file : microbit-1Countdown_to_Christmas__1_.hex
# NEEDS: Section 3 (the Jingle Bells tune). Nothing else if Section 2 is off
#        (it starts its own OLED screen and light strips). If Section 2 is on,
#        it reuses Section 2's setup.
#
# What it does:
#   At start-up: counts down 3, 2, 1 on the micro:bit's LED screen, then shows
#   a happy face and writes "Merry Christmas!" on the OLED screen.
#   Then, over and over: rainbow colours on the big light strip, warm white on
#   the small strip, and the Jingle Bells tune plays.
#
# SLOT: Forever loop (choose one of Sections 9 to 16). Sections 10 to 16 are
# stand-alone programs. If one of them is switched on it takes over the
# forever loop from Section 9, so Section 9 does not need to be switched off.
# If several are on, the lowest number wins. See the KEY at the top of the file.
# It starts OFF because Section 9 is the main program.
# =============================================================================

# ON/OFF SWITCH for this section. Set to True to use it instead of Section 9.
ENABLE_COUNTDOWN_ONLY = False

# --- Settings for this section ---
# How long each number of the countdown stays on screen (milliseconds).
COUNTDOWN_STEP_MS = 1000


def section_countdown_start():
    # Runs once at start-up (only if this section is on).
    global strip, strip2
    if not ENABLE_COUNTDOWN_ONLY:
        return
    if not ENABLE_SETUP:
        # Section 2 is off, so set up the OLED screen and light strips here
        # (sizes and pins are the settings from Section 2).
        OLED.init(OLED_WIDTH, OLED_HEIGHT)
        strip = neopixel.create(STRIP_PIN, STRIP_LIGHTS, NeoPixelMode.RGB)
        strip2 = neopixel.create(STRIP2_PIN, STRIP2_LIGHTS, NeoPixelMode.RGB)
        strip2.set_brightness(255)
        strip.show_color(neopixel.colors(NeoPixelColors.BLACK))
        strip2.show_color(neopixel.colors(NeoPixelColors.BLACK))
    # Count down 3, 2, 1 on the micro:bit's LED screen.
    basic.show_leds("""
        . # # # .
        . . . # .
        . # # # .
        . . . # .
        . # # # .
        """)
    basic.pause(COUNTDOWN_STEP_MS)
    basic.show_leds("""
        . # # # .
        . . . # .
        . # # # .
        . # . . .
        . # # # .
        """)
    basic.pause(COUNTDOWN_STEP_MS)
    basic.show_leds("""
        . . # . .
        . # # . .
        . . # . .
        . . # . .
        . # # # .
        """)
    basic.pause(COUNTDOWN_STEP_MS)
    basic.clear_screen()
    # Clear the OLED first, in case Section 2 already wrote on it.
    OLED.clear()
    basic.show_icon(IconNames.HAPPY)
    OLED.write_string_new_line("Merry Christmas!")


def on_countdown_forever():
    global jingle_stop
    # Rainbow on the big strip, warm white on the small strip, then the tune.
    strip.show_rainbow(1, 360)
    strip2.show_color(neopixel.rgb(WARM_WHITE_R, WARM_WHITE_G, WARM_WHITE_B))
    # Make sure an earlier "b" command (Section 5) has not left the tune stopped.
    jingle_stop = False
    jingle_bells()


# =============================================================================
# SECTION 11 - SMART INFRARED ALARMING SYSTEM (STAND-ALONE VERSION)
# Source file : microbit-2Smart_Infrared_Alarming_System.hex
# NEEDS: nothing if Section 2 is off (it starts its own OLED screen). If
#        Section 2 is on, it reuses Section 2's OLED setup.
#
# What it does: repeats forever (ten times a second) and checks the human
# body infrared sensor on pin 2:
#   - someone detected: writes "Look out! There's someone!" on the OLED
#     screen and plays a note
#   - nobody detected: writes "All goes well." and stops the sound
# (Section 9 has a similar motion alarm, command "r", using the same sensor.)
#
# SLOT: Forever loop (choose one of Sections 9 to 16). Sections 10 to 16 are
# stand-alone programs. If one of them is switched on it takes over the
# forever loop from Section 9, so Section 9 does not need to be switched off.
# If several are on, the lowest number wins. See the KEY at the top of the file.
# It starts OFF because Section 9 is the main program (it has a similar
# motion alarm, command "r", using the same sensor).
# =============================================================================

# ON/OFF SWITCH for this section. Set to True to use it instead of Section 9.
ENABLE_INFRARED_ALARM_ONLY = False

# --- Settings for this section ---
# The infrared sensor pin (P2) is a shared setting at the top of the file.


def section_infrared_alarm_setup():
    # Runs once at start-up. Skipped if Section 2 already did this work.
    if not ENABLE_INFRARED_ALARM_ONLY:
        return
    if ENABLE_SETUP:
        return
    # Start the OLED screen (size is the setting from Section 2).
    OLED.init(OLED_WIDTH, OLED_HEIGHT)


def on_infrared_alarm_forever():
    OLED.clear()
    if pins.digital_read_pin(INFRARED_SENSOR_PIN) == 1:
        # Someone is there: message and sound.
        OLED.write_string("Look out! There's someone!")
        music.play(music.tone_playable(262, music.beat(BeatFraction.WHOLE)), music.PlaybackMode.UNTIL_DONE)
    else:
        # Nobody there: all quiet.
        OLED.write_string("All goes well.")
        music.stop_all_sounds()
    basic.pause(100)


# =============================================================================
# SECTION 12 - SOUND CONTROL LIGHT FOR CHRISTMAS (STAND-ALONE VERSION)
# Source file : microbit-3Sound_Control_Light_for_Christmas.hex
# NEEDS: nothing if Section 2 is off (it sets up its own two light strips).
#        If Section 2 is on, it reuses Section 2's light strips.
#
# What it does: repeats forever and watches the room:
#   - It sends the light level and the sound level to the computer over the
#     USB cable each time round (handy for checking the numbers).
#   - If the room is dark (light level below 20) AND there is a noise (sound
#     level above 50), the big strip shows rainbow colours and the small strip
#     turns warm white, and they stay on for 10 seconds.
#   - Otherwise both light strips are turned off.
# Both readings go from 0 to 255. The light level comes from the micro:bit's
# own LED screen, which can sense light. The sound level is a relative
# reading, not real decibels (see the note in Section 16).
#
# SLOT: Forever loop (choose one of Sections 9 to 16). Sections 10 to 16 are
# stand-alone programs. If one of them is switched on it takes over the
# forever loop from Section 9, so Section 9 does not need to be switched off.
# If several are on, the lowest number wins. See the KEY at the top of the file.
# It starts OFF because Section 9 is the main program.
# =============================================================================

# ON/OFF SWITCH for this section. Set to True to use it instead of Section 9.
ENABLE_SOUND_LIGHT_ONLY = False

# --- Settings for this section ---
# The room counts as dark below this light level.
SOUND_LIGHT_DARK_LIMIT = 20
# A noise counts when the sound level is above this.
SOUND_LIGHT_NOISE_LIMIT = 50
# How long the lights stay on once triggered (milliseconds).
SOUND_LIGHT_ON_MS = 10000


def section_sound_light_setup():
    # Runs once at start-up. Skipped if Section 2 already did this work.
    global strip, strip2
    if not ENABLE_SOUND_LIGHT_ONLY:
        return
    if ENABLE_SETUP:
        return
    # Send serial messages over the USB cable (9600 speed).
    start_serial()
    # Create the two light strips (pins and sizes are the settings from
    # Section 2).
    strip = neopixel.create(STRIP_PIN, STRIP_LIGHTS, NeoPixelMode.RGB)
    strip2 = neopixel.create(STRIP2_PIN, STRIP2_LIGHTS, NeoPixelMode.RGB)


def on_sound_light_forever():
    # Send the two readings to the computer over USB.
    serial.write_numbers([input.light_level(), input.sound_level()])
    basic.pause(100)
    if input.light_level() < SOUND_LIGHT_DARK_LIMIT and SOUND_LIGHT_NOISE_LIMIT < input.sound_level():
        # Dark and noisy: rainbow on the big strip, warm white on the small one.
        strip.show_rainbow(1, 360)
        strip2.show_color(neopixel.rgb(WARM_WHITE_R, WARM_WHITE_G, WARM_WHITE_B))
        basic.pause(SOUND_LIGHT_ON_MS)
    else:
        strip.show_color(neopixel.colors(NeoPixelColors.BLACK))
        strip2.show_color(neopixel.colors(NeoPixelColors.BLACK))


# =============================================================================
# SECTION 13 - SMART TEMPERATURE CONTROL FAN (STAND-ALONE VERSION)
# Source file : microbit-4Smart_Temperature_Control_Fan.hex
# NEEDS: nothing if Section 2 is off (it starts its own OLED screen). If
#        Section 2 is on, it reuses Section 2's OLED setup.
#
# What it does: repeats forever (twice a second) and reads the temperature:
#   - hotter than the limit (26 degrees C): fan on, "Fan on" on the OLED
#   - otherwise: fan off, "Fan off" on the OLED
# The temperature is shown on the OLED screen each time.
# The fan is wired to the motor driver: pin 12 is IN+ and pin 13 is IN-.
# The on/off values are shared settings at the top of the file, so this
# section and Section 5 (commands g and h) always drive the fan the same way.
# The micro:bit measures temperature with its own chip, so the reading can
# differ a little from the real room temperature.
#
# SLOT: Forever loop (choose one of Sections 9 to 16). Sections 10 to 16 are
# stand-alone programs. If one of them is switched on it takes over the
# forever loop from Section 9, so Section 9 does not need to be switched off.
# If several are on, the lowest number wins. See the KEY at the top of the file.
# It starts OFF because Section 9 is the main program, and the Bluetooth fan
# commands "g" and "h" in Section 5 turn the fan on and off by hand.
# =============================================================================

# ON/OFF SWITCH for this section. Set to True to use it instead of Section 9.
ENABLE_TEMP_FAN_ONLY = False

# --- Settings for this section ---
# The fan turns on above this temperature (degrees Celsius).
FAN_TEMP_LIMIT = 26
# (The fan's two motor driver pins are shared settings at the top of the file.)
# How long to wait between readings (milliseconds).
FAN_PAUSE_MS = 500


def section_temp_fan_setup():
    # Runs once at start-up. Skipped if Section 2 already did this work.
    if not ENABLE_TEMP_FAN_ONLY:
        return
    if ENABLE_SETUP:
        return
    # Start the OLED screen (size is the setting from Section 2).
    OLED.init(OLED_WIDTH, OLED_HEIGHT)


def on_temp_fan_forever():
    # Show the temperature.
    OLED.write_num_new_line(input.temperature())
    if FAN_TEMP_LIMIT < input.temperature():
        # Too warm: fan on.
        OLED.new_line()
        OLED.write_string_new_line("Fan on")
        fan_on()
    else:
        # Cool enough: fan off.
        OLED.new_line()
        OLED.write_string_new_line("Fan off")
        fan_off()
    basic.pause(FAN_PAUSE_MS)
    OLED.clear()


# =============================================================================
# SECTION 14 - SMART ANTI-THEFT ALARM (STAND-ALONE VERSION)
# Source file : microbit-5Smart_Anti_theft_Alarm.hex
# NEEDS: nothing if Section 2 is off (it sets up its own OLED screen and
#        small light strip). If Section 2 is on, it reuses Section 2's setup.
#
# What it does: repeats forever and checks the sensor on pin 5:
#   - sensor triggered: plays a note, writes "Alarming" on the OLED screen,
#     and flashes the small 4-light strip red.
#   - not triggered: lights off, sound stopped, writes "Remaining normal".
#
# SLOT: Forever loop (choose one of Sections 9 to 16). Sections 10 to 16 are
# stand-alone programs. If one of them is switched on it takes over the
# forever loop from Section 9, so Section 9 does not need to be switched off.
# If several are on, the lowest number wins. See the KEY at the top of the file.
# It starts OFF because Section 9 already has a similar alarm (command "q"),
# although that one uses the big light strip and a different message.
# =============================================================================

# ON/OFF SWITCH for this section. Set to True to use it instead of Section 9.
ENABLE_ANTI_THEFT_ONLY = False

# --- Settings for this section ---
# The alarm sensor pin (P5) is a shared setting at the top of the file
# (ALARM_SENSOR_PIN), the same one Section 9's gas alarm reads.


def section_anti_theft_setup():
    # Runs once at start-up. Skipped if Section 2 already did this work.
    global strip2
    if not ENABLE_ANTI_THEFT_ONLY:
        return
    if ENABLE_SETUP:
        return
    # Start the OLED screen and create the small light strip (pin and size
    # are the settings from Section 2).
    OLED.init(OLED_WIDTH, OLED_HEIGHT)
    strip2 = neopixel.create(STRIP2_PIN, STRIP2_LIGHTS, NeoPixelMode.RGB)


def on_anti_theft_forever():
    OLED.clear()
    if pins.digital_read_pin(ALARM_SENSOR_PIN) == 1:
        # Alarm: sound, message, and a red flash.
        music.play(music.tone_playable(262, music.beat(BeatFraction.HALF)), music.PlaybackMode.UNTIL_DONE)
        OLED.write_string("Alarming")
        strip2.show_color(neopixel.colors(NeoPixelColors.RED))
        basic.pause(100)
        strip2.show_color(neopixel.colors(NeoPixelColors.BLACK))
        basic.pause(100)
    else:
        # All quiet.
        strip2.show_color(neopixel.colors(NeoPixelColors.BLACK))
        music.stop_all_sounds()
        OLED.write_string("Remaining normal")
        basic.pause(200)


# =============================================================================
# SECTION 15 - SMART DOORBELL (STAND-ALONE VERSION)
# Source file : microbit-6Smart_Doorbell.hex
# NEEDS: nothing if Section 2 is off (it starts its own OLED screen). If
#        Section 2 is on, it reuses Section 2's OLED setup.
#
# What it does: repeats forever and checks the two micro:bit buttons:
#   Button A = doorbell. Shows "there's someone" on the OLED screen and
#              plays a note.
#   Button B = door servo (pin 1) between 90 (open) and 180 (closed).
# (The original checked button B twice in the same pass, so holding it opened
# the door and closed it again straight away. Now it changes the door once
# per press.)
#
# SLOT: Forever loop (choose one of Sections 9 to 16) AND buttons A and B.
# This section reads the buttons itself, so when it is in charge of the
# forever loop it also takes over the buttons and Sections 7 and 8 are not
# plugged in. If another of Sections 10 to 14 is also on, the lower number
# wins (and then the buttons stay with Section 7 or 8). It starts OFF because
# the other sections are the main smart home program.
# =============================================================================

# ON/OFF SWITCH for this section. Set to True to use it instead of the
# door and sensor sections above.
ENABLE_DOORBELL_ONLY = False

# --- Settings for this section ---
# (The door servo pin and its open and closed angles are the settings in
# Section 1.)

# 0 = door closed, 1 = door open (what the original program calls "value").
doorbell_value = 0


def section_doorbell_setup():
    # Runs once at start-up. Skipped if Section 2 already did this work.
    if not ENABLE_DOORBELL_ONLY:
        return
    if ENABLE_SETUP:
        return
    # Start the OLED screen. (The servo start-up is done by Section 1.)
    OLED.init(OLED_WIDTH, OLED_HEIGHT)


def on_doorbell_forever():
    global doorbell_value
    # Button A: ring the doorbell.
    if input.button_is_pressed(Button.A):
        OLED.clear()
        OLED.write_string_new_line("there's someone")
        music.play(music.tone_playable(262, music.beat(BeatFraction.WHOLE)), music.PlaybackMode.UNTIL_DONE)
    # Button B: open the door if it is closed, close it if it is open.
    if input.button_is_pressed(Button.B):
        basic.pause(100)
        OLED.clear()
        if doorbell_value == 0:
            pins.servo_write_pin(DOOR_SERVO_PIN, DOOR_OPEN_ANGLE)
            doorbell_value = 1
        else:
            pins.servo_write_pin(DOOR_SERVO_PIN, DOOR_CLOSED_ANGLE)
            doorbell_value = 0
        # Wait until the button is let go, so one press changes the door once.
        while input.button_is_pressed(Button.B):
            basic.pause(20)


# =============================================================================
# SECTION 16 - SMART DECIBEL METER (STAND-ALONE VERSION)
# Source file : microbit-7Smart_Decibel_Meter.hex
# NEEDS: nothing if Section 2 is off (it sets up its own OLED screen and
#        light strip). If Section 2 is on, it reuses Section 2's setup.
#
# What it does: a sound level meter. Several times a second it reads the
# microphone on the micro:bit, then:
#   - writes the sound level number on the OLED screen
#   - draws it as a bar graph on the micro:bit's LED screen
#   - turns the big light strip blue (Low), yellow (Medium) or red (High)
#     and writes the word on the OLED screen
# Sound level goes from 0 (quiet) to 255 (loud):
#   below 85 = Low     85 to 169 = Medium     170 and above = High
#
# NOTE - THESE NUMBERS ARE NOT REAL DECIBELS (dB):
# The micro:bit's sound level is a relative reading from 0 to 255, where 0 is
# silence and 255 is the loudest sound the microphone can register. It is not
# measured on the real decibel scale. The cut-offs of 85 and 170 simply split
# that 0-255 range into three equal parts (255 divided by 3 = 85).
# In real life, about 85 dB is already loud enough to damage hearing after
# long exposure, and 170 dB is far beyond any sound in a normal home. So
# "Low", "Medium" and "High" here mean low, medium and high compared with
# what this microphone can pick up. They are NOT a hearing-safety guide.
# The name "decibel meter" is kept from the original program.
#
# SLOT: Forever loop (choose one of Sections 9 to 16). Sections 10 to 16 are
# stand-alone programs. If one of them is switched on it takes over the
# forever loop from Section 9, so Section 9 does not need to be switched off.
# If several are on, the lowest number wins. See the KEY at the top of the file.
# It starts OFF because Section 9 already has a simple sound meter (command
# "o").
# =============================================================================

# ON/OFF SWITCH for this section. Set to True to use it instead of Section 9.
ENABLE_DECIBEL_METER_ONLY = False

# --- Settings for this section ---
# Cut-off points between Low, Medium and High.
DB_LOW_LIMIT = 85
DB_HIGH_LIMIT = 170
# How long to wait between readings (milliseconds).
DB_PAUSE_MS = 200

# The latest sound reading.
sound_level = 0


def section_decibel_setup():
    # Runs once at start-up. Skipped if Section 2 already did this work.
    global strip
    if not ENABLE_DECIBEL_METER_ONLY:
        return
    if ENABLE_SETUP:
        return
    # Start the OLED screen and create the big light strip (pin and size
    # are the settings from Section 2).
    OLED.init(OLED_WIDTH, OLED_HEIGHT)
    strip = neopixel.create(STRIP_PIN, STRIP_LIGHTS, NeoPixelMode.RGB)


def on_decibel_forever():
    global sound_level
    # Read the microphone.
    sound_level = input.sound_level()
    OLED.new_line()
    OLED.write_num_new_line(sound_level)
    # Show the level as a bar graph on the micro:bit LEDs (0 to 255).
    led.plot_bar_graph(sound_level, 255)
    if sound_level < DB_LOW_LIMIT:
        strip.show_color(neopixel.colors(NeoPixelColors.BLUE))
        OLED.new_line()
        OLED.write_string_new_line("Low")
    if sound_level >= DB_LOW_LIMIT and sound_level < DB_HIGH_LIMIT:
        strip.show_color(neopixel.colors(NeoPixelColors.YELLOW))
        OLED.new_line()
        OLED.write_string_new_line("Medium")
    if sound_level >= DB_HIGH_LIMIT:
        strip.show_color(neopixel.colors(NeoPixelColors.RED))
        OLED.new_line()
        OLED.write_string_new_line("High")
    basic.pause(DB_PAUSE_MS)
    OLED.clear()


# =============================================================================
# MAIN PROGRAM
# Runs each section in order. Each section checks its own switch above.
# The slots (Bluetooth, buttons, forever loop) are decided here - see the KEY
# at the top of the file.
# =============================================================================

# --- Run once at start-up ---
section_servo_init()
section_setup()
section_led_setup()
section_door_setup()
section_countdown_start()
section_infrared_alarm_setup()
section_sound_light_setup()
section_temp_fan_setup()
section_anti_theft_setup()
section_doorbell_setup()
section_decibel_setup()

# --- SLOT E: decide which section runs the forever loop ---
# Start with the main program (Section 9), then let each stand-alone section
# take over if its switch is on. The assignments run from the highest number
# down to the lowest, so the LOWEST number that is switched on ends up in
# charge.
active_loop = 0
if ENABLE_SENSOR_LOOP:
    active_loop = 9
if ENABLE_DECIBEL_METER_ONLY:
    active_loop = 16
if ENABLE_DOORBELL_ONLY:
    active_loop = 15
if ENABLE_ANTI_THEFT_ONLY:
    active_loop = 14
if ENABLE_TEMP_FAN_ONLY:
    active_loop = 13
if ENABLE_SOUND_LIGHT_ONLY:
    active_loop = 12
if ENABLE_INFRARED_ALARM_ONLY:
    active_loop = 11
if ENABLE_COUNTDOWN_ONLY:
    active_loop = 10

# --- SLOT C: Bluetooth (Section 6 beats Section 5) ---
if ENABLE_BLUETOOTH_LED_ONLY:
    bluetooth.on_bluetooth_connected(on_led_bluetooth_connected)
    bluetooth.on_bluetooth_disconnected(on_led_bluetooth_disconnected)
elif ENABLE_BLUETOOTH:
    bluetooth.on_bluetooth_connected(on_bluetooth_connected)
    bluetooth.on_bluetooth_disconnected(on_bluetooth_disconnected)

# --- SLOT D: buttons and touch logo (Section 8 beats Section 7) ---
# If the doorbell (Section 15) is in charge of the forever loop, it reads the
# buttons itself, so nothing is plugged in here.
if active_loop == 15:
    pass
elif ENABLE_SMART_DOOR_ONLY:
    input.on_button_pressed(Button.A, on_door_button_a)
    input.on_button_pressed(Button.B, on_door_button_b)
    input.on_button_pressed(Button.AB, on_door_button_ab)
    input.on_logo_event(TouchButtonEvent.PRESSED, on_door_logo_pressed)
elif ENABLE_PASSWORD_DOOR:
    input.on_button_pressed(Button.A, on_button_pressed_a)
    input.on_button_pressed(Button.B, on_button_pressed_b)
    input.on_button_pressed(Button.AB, on_button_pressed_ab)
    input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

# --- SLOT E: start the forever loop that won ---
if active_loop == 9:
    basic.forever(on_forever)
elif active_loop == 10:
    basic.forever(on_countdown_forever)
elif active_loop == 11:
    basic.forever(on_infrared_alarm_forever)
elif active_loop == 12:
    basic.forever(on_sound_light_forever)
elif active_loop == 13:
    basic.forever(on_temp_fan_forever)
elif active_loop == 14:
    basic.forever(on_anti_theft_forever)
elif active_loop == 15:
    basic.forever(on_doorbell_forever)
elif active_loop == 16:
    basic.forever(on_decibel_forever)
