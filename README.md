# XIAO Thread Low Power

A minimal ESPHome firmware example for the Seeed Studio XIAO nRF52840 Sense. It runs as a Thread Sleepy End Device with a 10-second poll interval and has full OTA support.

The main things that contribute to the lower power consumption are:
* USB disabled
* External QSPI flash suspended
* MCUboot's serial interface disabled

## Power consumption

Average power consumption is roughly 19µA at 3.6V on the XIAO's battery pads with Home Assistant connected over Thread. This has been measured using a Nordic PPK2.

## License

All original source code and configuration files in this repository are licensed under the [MIT License](LICENSE). ESPHome and other third-party dependencies remain subject to their respective licenses. Compiled firmware incorporating the ESPHome runtime is subject to GPLv3.
