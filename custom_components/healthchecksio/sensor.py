"""Sensor platform for Healthchecksio."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from homeassistant.components.sensor import SensorDeviceClass, SensorEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import ATTRIBUTION, CHECK_STATUSES, DOMAIN

if TYPE_CHECKING:
    from .coordinator import HealthchecksioDataUpdateCoordinator


async def async_setup_entry(hass, config_entry, async_add_devices):
    """Setup sensor platform."""
    coordinator: HealthchecksioDataUpdateCoordinator = config_entry.runtime_data
    async_add_devices(
        HealthchecksioStatusSensor(
            check_name=check.get("name"),
            ping_url=check.get("ping_url"),
            unique_key=check.get("unique_key"),
            coordinator=coordinator,
        )
        for check in coordinator.data.get("checks", [])
    )


class HealthchecksioStatusSensor(CoordinatorEntity, SensorEntity):
    """Sensor with the exact status of a check."""

    coordinator: HealthchecksioDataUpdateCoordinator

    _attr_attribution = ATTRIBUTION
    _attr_device_class = SensorDeviceClass.ENUM
    _attr_options = CHECK_STATUSES
    _attr_translation_key = "status"

    def __init__(
        self,
        *,
        coordinator: HealthchecksioDataUpdateCoordinator,
        check_name: str | None = None,
        ping_url: str | None = None,
        unique_key: str | None = None,
    ):
        super().__init__(coordinator)
        self._check_name = check_name
        self._ping_url = ping_url
        self._unique_key = unique_key

        self._check_id = ping_url.split("/")[-1] if ping_url else unique_key
        self._attr_unique_id = f"{self._check_id}_status"

        self._attr_device_info = {
            "identifiers": {(DOMAIN, self.coordinator.config_entry.entry_id)},
            "name": "Healthchecks.io",
            "manufacturer": "SIA Monkey See Monkey Do",
        }

    def get_check(self) -> dict[str, Any]:
        """Get check data."""
        for check in self.coordinator.data.get("checks", []):
            if self._ping_url and self._ping_url == check.get("ping_url"):
                return check
            if self._unique_key and self._unique_key == check.get("unique_key"):
                return check
        return {}

    @property
    def name(self):
        """Return the name of the sensor, with the check ID if it has no name."""
        check_name = self.get_check().get("name", self._check_name) or self._check_id
        return f"{check_name} status"

    @property
    def native_value(self) -> str | None:
        """Return the status, or None (unknown) if it is not a known status."""
        status = self.get_check().get("status")
        return status if status in CHECK_STATUSES else None
