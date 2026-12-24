About the Project
This project is a wireless hand-tilt controlled servo motor built using an ESP32 DevKit, a tilt sensor (SW-520D) with a pull-down resistor, an Arduino Uno, and an SG90 micro servo motor. The goal was to wear the ESP32 and tilt sensor on my hand so that tilting left turns the servo motor left and tilting right turns it right—without any physical wire connecting the ESP32 to the servo.

Because a standard Arduino Uno doesn't have built-in Wi-Fi or Bluetooth—and I wanted to build the entire system using only the parts I already had—I designed the project around a laptop Wi-Fi-to-USB bridge. That way, the hand unit stays completely cordless while my laptop quietly relays the movement commands to the Arduino Uno over USB.

How It Works
The project works in three stages:

Detecting Hand Tilt (ESP32 + Tilt Sensor): Inside the tilt sensor is a tiny metal ball that rolls to open or close the circuit depending on the angle of my hand. The ESP32 reads this signal on GPIO 27 (stabilized by a pull-down resistor to ground and a 60 ms software debounce so hand shake doesn't cause jitter). Whenever the tilt state changes, the ESP32 toggles its onboard blue LED as visual feedback and sends either 0 (left) or 180 (right) over 2.4 GHz Wi-Fi using UDP on port 4210.

Relaying the Signal (Laptop Python Bridge): A lightweight Python script (bridge.py) running in VS Code on my laptop listens for incoming UDP packets on port 4210. The instant an angle arrives from the ESP32, the script forwards it over USB Serial (115200 baud) to the Arduino Uno's COM port.

Moving the Servo (Arduino Uno + SG90): The Arduino Uno continuously listens on its USB serial connection, reads each incoming angle, and rotates the SG90 servo motor connected to Pin 9 to match my hand's tilt.

Mistakes I Made & What I Learned
Building this taught me a lot of real-world hardware and networking debugging:

Wireless limits of Arduino Uno: I originally hoped the ESP32 could talk straight to the Arduino Uno wirelessly, and learned that standard Uno/Nano boards have no wireless radio—which led to the laptop UDP-to-Serial bridge workaround.

Arduino IDE board selection: Hitting the Missing FQBN error taught me to always select the exact board model (Arduino Uno vs. DOIT ESP32 DEVKIT V1) before compiling.

C++ syntax & networking mix-ups: I initially forgot double quotes around the Wi-Fi credentials and IP address in C++, and accidentally pasted my laptop's MAC address instead of its IPv4 address from ipconfig. It also reminded me never to leave real Wi-Fi passwords in shared error logs or public code.

2.4 GHz Wi-Fi & Serial Monitor gotchas: When the ESP32 appeared silent or stuck connecting, I learned to match the Serial Monitor baud rate to 115200, press the EN (Reset) button to see startup logs, and make sure the Wi-Fi network is 2.4 GHz (since the ESP32 doesn't support 5 GHz).

VS Code, Python & Windows permissions: I ran into VS Code's Restricted Mode disabling the Python extension until I trusted the workspace, fixed pip not being recognized in PowerShell by using py -m pip install pyserial, learned to close Arduino IDE's Serial Monitor so Windows wouldn't throw Access is denied on the COM port, and discovered that opening UDP port 4210 in Windows Firewall requires running PowerShell as Administrator.

Hardware debugging trick: Wiring the ESP32's onboard blue LED to mirror the tilt sensor made troubleshooting much easier—it let me immediately confirm the sensor and Wi-Fi were working before chasing down network and firewall issues.
