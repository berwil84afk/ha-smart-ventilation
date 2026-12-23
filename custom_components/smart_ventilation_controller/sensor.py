"""Sensoren: absolute Feuchte, Taupunkte, Laufzeit, Pause und Status."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.const import (
    PERCENTAGE,
    UnitOfTemperature,
    UnitOfTime,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.typing import StateType

from .const import UNIT_ABSOLUTE_HUMIDITY, WALL_HUMIDITY
from .controller import SmartVentilationConfigEntry, SmartVentilationController
from .entity import SmartVentilationEntity


@dataclass(frozen=True, kw_only=True)
class SmartVentilationSensorDescription(SensorEntityDescription):
    value_fn: Callable[[SmartVentilationController], StateType | datetime]
    attrs_fn: Callable[[SmartVentilationController], dict[str, Any]] | None = None


def _reading(attr: str) -> Callable[[SmartVentilationController], float | None]:
    return lambda c: getattr(c.readings, attr) if c.readings else None


def _ah(key: str, attr: str, icon: str) -> SmartVentilationSensorDescription:
    return SmartVentilationSensorDescription(
        key=key,
        translation_key=key,
        icon=icon,
        native_unit_of_measurement=UNIT_ABSOLUTE_HUMIDITY,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=2,
        value_fn=_reading(attr),
    )


def _dew_point(key: str, attr: str) -> SmartVentilationSensorDescription:
    return SmartVentilationSensorDescription(
        key=key,
        translation_key=key,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=1,
        value_fn=_reading(attr),
    )


SENSORS: tuple[SmartVentilationSensorDescription, ...] = (
    _ah("ah_indoor", "ah_indoor", "mdi:home-thermometer"),
    _ah("ah_outdoor", "ah_outdoor", "mdi:weather-cloudy"),
    _ah("ah_difference", "difference", "mdi:water-sync"),
    _dew_point("dew_point_indoor", "dew_point_indoor"),
    _dew_point("dew_point_outdoor", "dew_point_outdoor"),
    SmartVentilationSensorDescription(
        key="runtime",
        translation_key="runtime",
        icon="mdi:timer-outline",
        device_class=SensorDeviceClass.DURATION,
        native_unit_of_measurement=UnitOfTime.MINUTES,
        value_fn=lambda c: round(c.runtime.total_seconds() / 60) if c.runtime else 0,
    ),
    SmartVentilationSensorDescription(
        key="pause_until",
        translation_key="pause_until",
        icon="mdi:timer-pause",
        device_class=SensorDeviceClass.TIMESTAMP,
        value_fn=lambda c: c.pause_until,
    ),
    SmartVentilationSensorDescription(
        key="status",
        translation_key="status",
        icon="mdi:fan-alert",
        value_fn=lambda c: c.status,
        attrs_fn=lambda c: c.card_attributes(),
    ),
)

# Nur mit Wandsensor: ohne gemessene Wandtemperatur wäre der Wert eine trügerische Schätzung
WALL_SENSORS: tuple[SmartVentilationSensorDescription, ...] = (
    SmartVentilationSensorDescription(
        key=WALL_HUMIDITY,
        translation_key=WALL_HUMIDITY,
        icon="mdi:wall",
        device_class=SensorDeviceClass.HUMIDITY,
        native_unit_of_measurement=PERCENTAGE,
        state_class=SensorStateClass.MEASUREMENT,
        suggested_display_precision=0,
        value_fn=_reading("wall_rh"),
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: SmartVentilationConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    controller = entry.runtime_data
    descriptions = SENSORS + (WALL_SENSORS if controller.has_wall_sensor else ())
    async_add_entities(
        SmartVentilationSensor(controller, description) for description in descriptions
    )


# Kartendaten ändern sich jede Minute; nur der Status-Code kommt in den Verlauf
CARD_ATTRIBUTES_UNRECORDED = frozenset(
    {
        "fan_on", "automatic", "indoor_temperature", "indoor_humidity", "outdoor_temperature",
        "outdoor_humidity", "absolute_humidity_indoor", "absolute_humidity_outdoor", "difference",
        "dew_point_indoor", "dew_point_outdoor", "buffer_on", "buffer_off", "runtime_minutes",
        "pause_until", "night_enabled", "night_start", "night_end", "night_active",
        "indoor_temperature_entity", "indoor_humidity_entity", "outdoor_temperature_entity",
        "outdoor_humidity_entity",
    }
)


class SmartVentilationSensor(SmartVentilationEntity, SensorEntity):
    _unrecorded_attributes = CARD_ATTRIBUTES_UNRECORDED
    entity_description: SmartVentilationSensorDescription

    @property
    def native_value(self) -> StateType | datetime:
        return self.entity_description.value_fn(self.controller)

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        if self.entity_description.attrs_fn is None:
            return None
        return self.entity_description.attrs_fn(self.controller)
