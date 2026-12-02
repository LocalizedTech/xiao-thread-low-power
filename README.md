# XIAO Thread Low Power

A minimal ESPHome firmware example for the Seeed Studio XIAO nRF52840 Sense. It runs as a Thread Sleepy End Device, polling its parent once per second while keeping the ESPHome API available for Home Assistant.

The application leaves USB disabled and sends logs over the ESPHome API. Firmware updates run over Thread, and a small local component disables MCUboot's serial interface to reduce idle current.

## Power consumption

Average idle current is about **45 µA** at 3.6 V with USB disconnected, the red LED off, and Home Assistant connected over Thread.

## License

All original source code and configuration files in this repository are licensed under the [MIT License](LICENSE). ESPHome and other third-party dependencies remain subject to their respective licenses. Compiled firmware incorporating the ESPHome runtime is subject to GPLv3.
