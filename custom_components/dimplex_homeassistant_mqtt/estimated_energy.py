"""Restorable estimated electrical energy sensor for Dimplex MQTT."""
from datetime import timedelta
from time import monotonic

from homeassistant.components.sensor import (
    RestoreSensor, SensorDeviceClass, SensorStateClass,
)
from homeassistant.const import UnitOfEnergy
from homeassistant.helpers.event import async_track_time_interval
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .utils.power import (
    EnergyAccumulator, MAX_SAMPLE_AGE, electrical_power,
)


class EstimatedElectricalEnergy(CoordinatorEntity, RestoreSensor):
    """Estimate energy from the experimental electrical power register."""

    _attr_has_entity_name = True
    _attr_translation_key = "experimental_electrical_energy"
    _attr_device_class = SensorDeviceClass.ENERGY
    _attr_state_class = SensorStateClass.TOTAL_INCREASING
    _attr_native_unit_of_measurement = UnitOfEnergy.KILO_WATT_HOUR
    _attr_suggested_display_precision = 3

    def __init__(self, coordinator):
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.device_id}_experimental_electrical_energy"
        self._attr_device_info = {
            "identifiers": {(DOMAIN, coordinator.device_id)},
            "name": "Dimplex MQTT Gateway",
            "manufacturer": "Dimplex",
            "model": "MQTT Gateway",
        }
        self._accumulator = EnergyAccumulator()
        self._ready = False

    def _power(self, now):
        sample = self.coordinator.power_sample_time
        if (not self.coordinator.connected
                or not self.coordinator.last_update_success
                or sample is None or now - sample > MAX_SAMPLE_AGE):
            return None
        return electrical_power((self.coordinator.data or {}).get("2668i"))

    @property
    def available(self):
        return self._ready and self._power(monotonic()) is not None

    @property
    def native_value(self):
        return self._accumulator.total

    async def async_added_to_hass(self):
        await super().async_added_to_hass()
        previous = await self.async_get_last_sensor_data()
        if previous is not None and previous.native_unit_of_measurement == UnitOfEnergy.KILO_WATT_HOUR:
            self._accumulator.restore(previous.native_value)
        self._ready = True
        self._update_energy()
        self.async_on_remove(async_track_time_interval(
            self.hass, self._update_energy, timedelta(seconds=30),
        ))

    def _handle_coordinator_update(self):
        if self._ready:
            self._update_energy()

    def _update_energy(self, _now=None):
        now = monotonic()
        self._accumulator.update(now, self._power(now))
        self.async_write_ha_state()
