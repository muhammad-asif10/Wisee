
import subprocess
import re



def get_wifi_info():
    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=5
        )

        output = result.stdout

        def extract(field):
            pattern = rf"^\s*{re.escape(field)}\s*:\s*(.+)$"
            match = re.search(pattern, output, re.MULTILINE | re.IGNORECASE)
            return match.group(1).strip() if match else "N/A"

        signal = extract("Signal")
        rssi = extract("Rssi")

        if signal == "N/A":
            return None

        return {
            "ssid": extract("SSID"),
            "state": extract("State"),
            "signal": int(re.search(r"\d+", signal).group()),
            "rssi": rssi,
            "receive": extract("Receive rate (Mbps)"),
            "transmit": extract("Transmit rate (Mbps)"),
            "channel": extract("Channel"),
            "band": extract("Band"),
            "radio": extract("Radio type"),
            "bssid": extract("AP BSSID"),
            "adapter": extract("Description")
        }

    except Exception as error:
        print("WiFi error:", error)
        return None


def scan_wifi_networks():
    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "networks", "mode=bssid"],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=10
        )

        networks = []
        current = None

        for line in result.stdout.splitlines():

            ssid_match = re.match(
                r"^\s*SSID\s+\d+\s*:\s*(.*)", line
            )

            bssid_match = re.match(
                r"^\s*BSSID\s+\d+\s*:\s*(.*)", line
            )

            signal_match = re.match(
                r"^\s*Signal\s*:\s*(\d+)%", line
            )

            channel_match = re.match(
                r"^\s*Channel\s*:\s*(.*)", line
            )

            if ssid_match:
                if current:
                    networks.append(current)

                current = {
                    "ssid": ssid_match.group(1).strip() or "<Hidden>",
                    "signal": "N/A",
                    "channel": "N/A",
                    "bssid": "N/A"
                }

            elif current is not None:

                if bssid_match:
                    current["bssid"] = bssid_match.group(1).strip()

                elif signal_match:
                    current["signal"] = int(signal_match.group(1))

                elif channel_match:
                    current["channel"] = channel_match.group(1).strip()

        if current:
            networks.append(current)

        return networks

    except Exception as error:
        print("Scanner error:", error)
        return []
