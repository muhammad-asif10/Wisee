# Wisee

A lightweight Windows desktop app that displays the signal strength and connection details for the currently connected Wi-Fi network. The interface refreshes every second and uses color to indicate signal quality.

## Screenshot

![WiFi Signal Monitor showing live signal strength and connection details](assets/wifi-signal-monitor.png)

## Features

- Live Wi-Fi signal strength, refreshed every second
- Connected network name
- RSSI, receive and transmit rates, channel, frequency band, and radio type
- Signal-quality colors: green (70% and above), yellow (40–69%), and red (below 40%)
- A clear disconnected state when Windows does not report an active Wi-Fi connection

## Requirements

- Windows with a Wi-Fi adapter
- Python 3
- Tkinter (typically included with the standard Windows Python installer)

The app reads connection details using Windows' built-in `netsh` command. It does not require third-party Python packages.

## Run

Open PowerShell or Command Prompt in the project folder and run:

```powershell
py main.py
```

If the `py` launcher is not available, use:

```powershell
python main.py
```

## Project files

| File | Purpose |
| --- | --- |
| `main.py` | Builds the Tkinter interface and refreshes the displayed connection data |
| `wifi_monitor.py` | Reads Wi-Fi connection details and includes a helper for scanning nearby networks |
| `requirements.txt` | Lists the Python standard-library modules used by the project |
| `assets/wifi-signal-monitor.png` | Screenshot shown above |

## Troubleshooting

- **“Not connected” appears:** Connect to a Wi-Fi network and try again. The app relies on Windows `netsh wlan` output.
- **Tkinter is unavailable:** Install or modify your Python installation to include the Tcl/Tk support.
- **The app does not start:** Confirm that Python is installed and run `py main.py` from the directory containing `main.py`.