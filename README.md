# Dimplex Home Assistant MQTT

Community fork of the official Home Assistant integration for Dimplex heating systems via MQTT. This fork is not an official Dimplex release.

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=csdresden&repository=dimplex_homeassistant_mqtt&category=integration)

The integration connects directly to a Dimplex MQTT Gateway and exposes heating system data as Home Assistant entities for monitoring, control, dashboards, and automations.

## Features

- MQTT-based communication
- Automatic entity discovery
- Sensors
- Binary sensors
- Number entities
- Select entities
- Device diagnostics
- Local network operation
- Config Flow support
- HACS compatible
- No cloud dependency

## Experimental energy monitoring (1.0.5.1)

This fork adds read-only power sensors for MQTT registers 2666i (thermal),
2667i (environmental) and 2668i (electrical), interpreted as raw × 0.01 kW,
and an instantaneous COP calculated from the thermal/electrical ratio.
The register interpretation is provisional, based on
[community research](https://github.com/Lenor356/ha-dimplex-system-m/blob/main/docs/modbus-register.md).
Check values against the heat pump display and an independent meter before
using them for billing, energy statistics or automations. Not all devices
publish these registers; missing entities are not fabricated.

The estimated electrical energy sensor integrates nonnegative electrical power
in kWh using the left rule, updates at least every 30 seconds when available,
and restores its last saved value after a Home Assistant restart. It starts at
zero and does not backfill historical energy. It skips disconnected periods,
intervals over 120 seconds, and samples older than five minutes. Since MQTT
may publish only changes, long constant-power periods may be undercounted.
A connected gateway does not prove that cached values are current. Auxiliary
loads and backup heaters may be omitted. This is not a calibrated meter.

After verifying the reading, select the estimated electrical energy sensor
in Home Assistant's Energy dashboard. Use HA Utility Meter helpers for
daily/monthly/yearly totals. A seasonal performance factor is not provided
until the electrical and thermal measurement boundaries are validated.

Diagnostics now include numeric MQTT register values (no device serial
metadata). Review the exported file for sensitive information before sharing.

## Installation

### HACS

1. Open **HACS** in Home Assistant.
2. Navigate to **Integrations**.
3. Click **Custom repositories**.
4. Add the repository URL.
5. Select **Integration** as the category.
6. Install **Dimplex MQTT**.
7. Restart Home Assistant.

### Manual Installation

Copy the integration folder:

```text
custom_components/dimplex_homeassistant_mqtt
```

to:

```text
/config/custom_components/dimplex_homeassistant_mqtt
```

Restart Home Assistant.

## Configuration

1. Navigate to:

   ```text
   Settings → Devices & Services
   ```

2. Click:

   ```text
   Add Integration
   ```

3. Search for:

   ```text
   Dimplex Home Assistant MQTT
   ```

4. Enter:

   - MQTT Host
   - Password 
   
   The default password can be obtained from **Service Data** within the Dimplex Home App.
      - **Android**: https://play.google.com/store/apps/details?id=de.glendimplex.dimplexhome
      - **iOS**: https://apps.apple.com/de/app/dimplex-home/id1511894545
      - **Windows**: https://apps.microsoft.com/detail/9n7km4dl2k02


5. Finish the setup wizard.

## Entities

The integration automatically creates entities based on values received from the Dimplex MQTT Gateway.

Examples include:

- Temperature sensors
- Heating circuit values
- Operating modes
- Compressor status
- Alarm states
- Setpoints
- Read/write parameters

Available entities depend on the connected Dimplex system and gateway configuration.

## Diagnostics

Diagnostics can be downloaded from:

```text
Settings → Devices & Services
→ Dimplex Home Assistant MQTT
→ Download Diagnostics
```

The diagnostics report contains:

- MQTT connection status
- Client ID
- Subscribed topics
- Device information
- Configuration details (sensitive information is redacted)

## Requirements

- Home Assistant
- Dimplex MQTT Gateway
- Network connectivity between Home Assistant and the gateway

## Troubleshooting

### MQTT Connection Issues

Verify:

- MQTT broker is running
- Host and password are valid
- Network connectivity is available
- Firewall rules allow MQTT traffic

### Missing Entities

Verify:

- The heatpump configuration is complete
- The integration is connected

Check Home Assistant logs for additional information.

## Contributing

Bug reports, feature requests, and pull requests are welcome.

## License

This project is licensed under the MIT License. See the LICENSE file for details.

---

**Dimplex Home Assistant MQTT** provides seamless integration between Dimplex heating systems and Home Assistant through reliable local MQTT communication.
