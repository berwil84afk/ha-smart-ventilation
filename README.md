<p align="center">
  <img src="https://raw.githubusercontent.com/berwil84afk/ha-smart-ventilation/main/custom_components/smart_ventilation_controller/brand/icon@2x.png" alt="Smart ventilation controller" width="160">
</p>

<h1 align="center">Smart ventilation controller</h1>

<p align="center">
  Ventilates basements and other damp rooms only when it actually makes them drier.
</p>

<p align="center">
  <picture><img src="https://img.shields.io/github/v/release/berwil84afk/ha-smart-ventilation" alt="Release"></picture>
  <picture><img src="https://img.shields.io/github/last-commit/berwil84afk/ha-smart-ventilation" alt="Last commit"></picture>
  <picture><img src="https://img.shields.io/github/commit-activity/m/berwil84afk/ha-smart-ventilation" alt="Commit activity"></picture>
  <a href="https://github.com/berwil84afk/ha-smart-ventilation/issues"><img src="https://img.shields.io/github/issues/berwil84afk/ha-smart-ventilation" alt="Issues"></a>
  <picture><img src="https://img.shields.io/badge/dynamic/json?color=41BDF5&logo=home-assistant&label=Active%20installations&cacheSeconds=15600&url=https://analytics.home-assistant.io/custom_integrations.json&query=$.smart_ventilation_controller.total" alt="Active installations"></picture>
  <a href="https://github.com/hacs/integration"><img src="https://img.shields.io/badge/HACS-Default-41BDF5.svg" alt="HACS Default"></a>
  <picture><img src="https://img.shields.io/badge/Home%20Assistant-2024.12%2B-18BCF2.svg" alt="Home Assistant 2024.12+"></picture>
  <a href="https://github.com/berwil84afk/ha-smart-ventilation/actions/workflows/validate.yml"><img src="https://github.com/berwil84afk/ha-smart-ventilation/actions/workflows/validate.yml/badge.svg" alt="Validate"></a>
  <a href="https://buymeacoffee.com/berwil84afk"><img src="https://img.shields.io/badge/Buy%20me%20a%20coffee-FFDD00?logo=buymeacoffee&logoColor=black" alt="Buy me a coffee"></a>
</p>

<p align="center">
  <b>🇬🇧 English</b> · <a href="https://github.com/berwil84afk/ha-smart-ventilation/blob/main/README.de.md">🇩🇪 Deutsch</a>
</p>

---

## Why this integration?

People with a damp basement often ventilate by gut feeling or by **relative** humidity. That easily backfires: in summer, warm outdoor air flows through the open window or the fan into the cool basement. There it cools down, its relative humidity rises, and water condenses on the cold walls. Ventilating makes the basement **wetter instead of drier**.

What matters is not relative but **absolute humidity**: how many grams of water a cubic metre of air actually contains. Ventilation only dries a room when the outdoor air holds less water than the indoor air.

**Summer example:**

| | Temperature | Relative humidity | Absolute humidity |
|---|---|---|---|
| Outdoor | 25 °C | 60 % | **13.8 g/m³** |
| Basement | 16 °C | 75 % | **10.2 g/m³** |

The outdoor relative humidity is lower, yet every cubic metre of outdoor air brings about 3.6 g of **additional** water into the basement. The dew point of the outdoor air is 16.7 °C, above the basement temperature, so condensation forms on the walls. → **Don't ventilate.**

**Winter example:**

| | Temperature | Relative humidity | Absolute humidity |
|---|---|---|---|
| Outdoor | 2 °C | 90 % | **5.0 g/m³** |
| Basement | 14 °C | 70 % | **8.4 g/m³** |

Although it looks "wet" outside, the cold air holds much less water. Every cubic metre of outdoor air carries about 3.4 g of moisture out of the basement. → **Ventilating pays off.**

The Smart ventilation controller does exactly this calculation around the clock and switches your fan automatically.

## What it does

- **Switches by absolute humidity:** The fan only runs when the indoor air holds noticeably more water than the outdoor air. Separate turn-on and turn-off thresholds (hysteresis) keep the fan from cycling on and off.
- **Prevents condensation:** If the outdoor dew point is too close to the wall temperature, the fan stays off. Without a wall sensor, the indoor temperature is used as an approximation.
- **Ventilates only when needed:** It only starts above an adjustable indoor humidity and stops below a second, lower one (hysteresis), even if the outdoor air is drier.
- **Protects fan and room:** After a maximum continuous runtime, a forced pause follows. Runtime and pause survive a Home Assistant restart.
- **Optional quiet hours:** The fan stays off during a time window of your choice, also across midnight.
- **Multiple fans:** Optionally add more fans, e.g. for supply and exhaust air. They are always switched together with the main fan.
- **Battery operation:** If the fan runs on a battery or power station, the controller watches the battery level and stops turning the fan on below an adjustable limit.
- **Ignores bad readings:** Unavailable sensors or implausible values (e.g. 0 % humidity from weather stations) never cause wrong switching.
- **Makes the values visible:** Absolute humidity indoor and outdoor, the difference, dew points, runtime and a readable status are available as sensors with history.
- **Notifies on request:** Via notify entities (e.g. Telegram) or legacy notify services (e.g. the Companion app), selectable per event.
- **Entirely in the UI:** No YAML, no helpers, no templates. Set up as many rooms as you like, each independently.
- **Own dashboard card:** image, values or mini layout, settings directly in the card.

## Requirements

- Home Assistant **2024.12** or newer
- A **temperature** and a **humidity sensor indoors**
- A **temperature** and a **humidity sensor outdoors** (e.g. a weather station)
- At least one switchable **fan**: `switch`, `fan`, `light` or `input_boolean` (e.g. an inline duct fan on a smart plug); more fans are optional
- Optional: a **wall temperature** sensor for more accurate condensation protection and the humidity at the wall
- For battery operation: a **battery level** sensor in %

## Installation

### Via HACS (recommended)

[![Open the repository in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=berwil84afk&repository=ha-smart-ventilation&category=integration)

Or manually in HACS:

1. In HACS, open **⋮ → Custom repositories** in the top right corner.
2. Add `https://github.com/berwil84afk/ha-smart-ventilation` with type **Integration**.
3. Download **Smart ventilation controller** and restart Home Assistant.

### Manual

1. Copy the folder `custom_components/smart_ventilation_controller` to `/config/custom_components/`.
2. Restart Home Assistant.

## Setup

[![Add integration](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=smart_ventilation_controller)

Or: *Settings → Devices & services → Add integration → Smart ventilation controller*.

1. Enter a **name**, e.g. "Basement". It determines the entity names, e.g. `sensor.basement_status`.
2. Select the **sensors** for indoor and outdoor, optionally a wall temperature sensor.
3. Select the **fan**, and optionally more fans under "Additional fans" that are switched along with it.
4. Choose the **power source**: "Grid" (default) or "Battery". For a battery, also select the **battery level** sensor. Both can be changed later under **Configure**.

Done. Control starts right away with sensible defaults.

For each additional room, simply add the integration again. Sensors and fans can be changed later via **⋮ → Reconfigure**.

## Settings

### Thresholds (directly on the dashboard)

The thresholds are entities of the device and can be changed on the dashboard at any time:

| Entity | Default | Meaning |
|---|---|---|
| Turn-on buffer | 2.5 g/m³ | How much more water the indoor air must hold for the fan to turn on |
| Turn-off buffer | 1.0 g/m³ | If the difference drops below this, the fan turns off again |
| Dew point safety margin | 2 °C | How far the outdoor dew point must stay below the wall temperature |
| Turn-on indoor humidity | 55 % | The fan only turns on at or above this value (formerly "Minimum indoor humidity") |
| Turn-off indoor humidity | 50 % | A running fan turns off below this value. Setups from before v1.5.1 keep their previous value |
| Minimum battery level | 20 % | Battery only: below this, the fan is not turned on and a running fan is turned off; released again at limit + 5 %, at most 100 % |

### Options (via "Configure")

| Option | Default | Meaning |
|---|---|---|
| Power source | Grid | "Grid" or "Battery" |
| Battery level | – | Battery only: sensor with the battery level in % (required) |
| Maximum continuous runtime | 60 min | Forced pause afterwards; 0 = unlimited |
| Forced pause | 60 min | Minimum pause after the maximum runtime; 0 = no pause |
| Enable quiet hours | off | Turns the fan off during the chosen time window |
| Quiet hours from / until | 00:00 / 06:00 | Can span midnight, e.g. 22:00–06:00 |
| Notify entities | – | e.g. `notify.telegram_bot_…` |
| Notify services | – | e.g. `mobile_app_phone` |
| Notify on | on, off, pause, quiet hours, low battery | Also available: ventilation blocked by condensation risk |

Without a notify target, no messages are sent.

## Entities

Entity names follow the Home Assistant language (English or German). Example for an entry named "Basement" on an English installation:

| Entity | Description |
|---|---|
| `sensor.basement_status` | Status text, e.g. "🟢 Active – ventilating (diff 3.1 g/m³)"; the `code` attribute is meant for your own automations |
| `sensor.basement_absolute_humidity_indoor` | Absolute humidity indoors (g/m³) |
| `sensor.basement_absolute_humidity_outdoor` | Absolute humidity outdoors (g/m³) |
| `sensor.basement_humidity_difference` | Indoor minus outdoor (g/m³) |
| `sensor.basement_dew_point_indoor` | Indoor dew point (°C) |
| `sensor.basement_dew_point_outdoor` | Outdoor dew point (°C) |
| `sensor.basement_humidity_at_the_wall` | Only with a wall sensor: relative humidity directly at the wall (%), see [below](#humidity-at-the-wall) |
| `sensor.basement_runtime` | Current fan runtime (min); with several fans, since the first one turned on |
| `sensor.basement_pause_until` | End of the forced pause |
| `binary_sensor.basement_ventilation_useful` | On when all conditions for ventilating are met |
| `binary_sensor.basement_condensation_risk` | On when ventilating could cause condensation |
| `binary_sensor.basement_quiet_hours` | On while quiet hours are active |
| `binary_sensor.basement_forced_pause` | On during the forced pause |
| `button.basement_restore_default_values` | Resets all thresholds to their defaults |
| `switch.basement_automatic_mode` | Control on/off; when switched off, the fan keeps its current state |
| `binary_sensor.basement_battery_level_too_low` | Battery only: on while the battery level blocks ventilation |
| `number.basement_…` | The thresholds (see above); "Minimum battery level" for battery only |

Thresholds, automatic mode, the runtime and a running pause are kept across restarts.

Status texts and notification messages follow the Home Assistant language as well: German for German installations, English for all others. The `code` attribute of the status sensor is language-independent.

### Humidity at the wall

Room air cools down at a cold wall, so its relative humidity is higher there than in the middle of the room. Example: 20 °C and 57 % in the room give about 83 % at a wall of 14 °C. With a wall temperature sensor, the integration calculates this value from the measured temperatures.

- **Permanently above about 80 %** is a warning sign: mold can grow on the wall.
- **Lower values do not rule out mold.** The value only applies to the spot where the sensor is mounted. Corners and walls behind furniture can be colder.
- Mount the sensor directly on the wall surface, at the coldest spot if possible.

The value is for information only and does not control the fan. Without a wall sensor it is deliberately not offered, because an estimate could give a false sense of security.

## How it decides

If several fans are configured, they act as a group: the group counts as "running" as soon as one fan is on, and all reachable fans are always switched together. A single unreachable fan does not block control of the others.

The integration evaluates on every sensor change and additionally once a minute, in this order:

1. **Fan unreachable** or **automatic mode off** → do nothing.
2. **Quiet hours active** → fan off, do not turn on.
3. **Maximum runtime reached** → fan off, start forced pause.
4. **Battery only:**
   - Battery level below the limit → fan off, do not turn on. Released again only at limit + 5 % (at most 100 %), so the fan does not keep cycling.
   - Battery level unknown → do not turn on; a running fan is controlled as usual.
5. **Readings invalid** (including temperatures outside −50 to 80 °C) → do not switch.
6. **Fan running** → turn off as soon as
   - indoor humidity drops below the turn-off humidity, **or**
   - the difference drops below the turn-off buffer, **or**
   - the outdoor dew point reaches the wall temperature, **or**
   - a configured wall sensor has failed for more than 30 minutes.
7. **Fan off** → turn on if
   - no forced pause is active, **and**
   - a configured wall sensor provides a value, **and**
   - indoor humidity is at least the turn-on humidity, **and**
   - the difference is greater than the turn-on buffer, **and**
   - the outdoor dew point is at least the safety margin below the wall temperature.

If the wall sensor fails, its last value is used for up to 30 minutes, because walls change temperature slowly.

If the fan does not report its new state, the command is repeated after one minute at the earliest.

Absolute humidity and dew point are calculated with the Magnus formula. Temperatures in °F or K are converted automatically.

## Dashboard card

The integration ships its own card. It is registered in the frontend automatically, no extra HACS frontend install or resource is needed.

*Edit dashboard → Add card → "Smart ventilation controller"*, then pick the device in the editor. The card finds all sensors of that device by itself.

| Layout | Content |
|---|---|
| **Image** (default) | Basement wall with fan as background, indoor and outdoor values, difference on the duct, status bar; the image turns gray while the fan is off |
| **Values** | Two tiles indoor/outdoor, automatic switch, hints for quiet hours, runtime and pause |
| **Mini** | One line with fan, status and difference |

Options in the card editor: absolute humidity, dew points, difference bar with switching thresholds, gray filter, custom background image and what a tap does.

Clicking a value (temperature, humidity, absolute humidity, dew point, difference) opens the **history** of that sensor.

The gear icon opens **settings directly in the card**: automatic mode, turn-on/turn-off humidity, both buffers and the dew point margin (with a battery also the minimum battery level). At the bottom, **"Restore default values"** resets all thresholds (with confirmation). Runtime, quiet hours and notifications stay under the integration's *Configure*; the card links there.

As YAML:

```yaml
type: custom:smart-ventilation-card
device: <device id>
layout: image          # image | values | mini
show_absolute_humidity: true
show_dew_points: false
show_difference_bar: true
gray_when_off: true
allow_settings: true
tap: more-info         # more-info | toggle_automatic | none
# image: /local/my-image.png
```

The card's values are attributes of the status sensor. They are not stored in the history.

## Examples

### Simple entities card

```yaml
type: entities
title: Basement ventilation
entities:
  - entity: sensor.basement_status
  - entity: switch.basement_automatic_mode
  - entity: sensor.basement_absolute_humidity_indoor
  - entity: sensor.basement_absolute_humidity_outdoor
  - entity: sensor.basement_humidity_difference
  - entity: binary_sensor.basement_condensation_risk
  - entity: sensor.basement_runtime
```

### Custom notification using the status code

To send messages to different recipients or in your own language, leave the integration's notifications empty and react to the `code` attribute of the status sensor instead:

```yaml
alias: Basement ventilation – quiet hours
triggers:
  - trigger: state
    entity_id: sensor.basement_status
    attribute: code
    to: night
actions:
  - action: notify.send_message
    target:
      entity_id: notify.telegram_family
    data:
      message: "🌙 Basement ventilation paused for quiet hours."
```

Possible codes: `running`, `off`, `pause`, `night`, `difference_low`, `min_humidity`, `condensation`, `wall_unavailable`, `invalid`, `disabled`, `fan_unavailable`, `battery_low`, `battery_unknown`, `error`.

## Icon

The integration's own icon is shown from Home Assistant **2026.3**. Older versions show a placeholder icon; functionality is not affected.

## Issues and ideas

Please report bugs or ideas as an [issue](https://github.com/berwil84afk/ha-smart-ventilation/issues). Helpful details are the Home Assistant version and the messages from the log (*Settings → System → Logs*).

## License

Released under the [MIT License](https://github.com/berwil84afk/ha-smart-ventilation/blob/main/LICENSE).
