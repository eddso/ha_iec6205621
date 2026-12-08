# IEC 62056-21 electricity meter

Custom integration for Home Assistant that reads electricity meters through the
IEC 62056-21 optical interface (IR read/write head) connected to a serial port.

<!-- ha-marketplace:exclude-start -->
[![Open your Home Assistant instance and open a repository inside the Home Assistant Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=eddso&repository=ha_iec6205621&category=integration)
[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=iec6205621)
<!-- ha-marketplace:exclude-end -->

## Features

- Polls the meter every 5 minutes
- Energy consumption total (kWh)
- Energy feed total (kWh)
- Device information: manufacturer, model, firmware version, serial number

## Requirements

- Home Assistant 2026.11 or newer
- An IEC 62056-21 optical read/write head (IR eye) connected via USB or serial
- A meter that supports the IEC 62056-21 mode C readout (300 baud
  identification, 9600 baud data transfer)

<!-- ha-marketplace:exclude-start -->
## Installation

### Home Assistant Marketplace / HACS

1. Open the Marketplace (or HACS) and add
   `https://github.com/eddso/ha_iec6205621` as a custom repository of type
   **Integration**.
2. Install **IEC 62056-21 electricity meter Integration**.
3. Restart Home Assistant.

### Manual

```bash
cd /config/custom_components
wget https://github.com/eddso/ha_iec6205621/archive/refs/heads/main.tar.gz
tar -xzf main.tar.gz
cp -r ha_iec6205621-main/custom_components/iec6205621 .
rm -rf ha_iec6205621-main main.tar.gz
```

Restart Home Assistant afterwards.
<!-- ha-marketplace:exclude-end -->

## Setup

1. Go to **Settings → Devices & services → Add integration**.
2. Search for **IEC 62056-21**.
3. Enter the serial port of the IR read head.

Use the stable `/dev/serial/by-id/...` path instead of `/dev/ttyUSB0`. The
`ttyUSB` number can change after a reboot or when the adapter is replugged,
which makes the configured port unusable.

## Entities

| Entity | Unit | Description |
| --- | --- | --- |
| Energy Consumption Total | kWh | Energy drawn from the grid (OBIS 1.8.0) |
| Energy Feed Total | kWh | Energy fed into the grid (OBIS 2.8.0) |

## Debugging

Add the following to `configuration.yaml`:

```yaml
logger:
  default: warning
  logs:
    custom_components.iec6205621: debug
```

Include the debug log when opening an issue.

## License

MIT
