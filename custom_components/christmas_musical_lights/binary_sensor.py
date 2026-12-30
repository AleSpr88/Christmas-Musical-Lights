from homeassistant.components.binary_sensor import BinarySensorEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .const import DOMAIN

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([
        ChristmasLightsBinarySensor(coordinator, "quiet_mode", "quiet_mode", "mdi:volume-off"),
        ChristmasLightsBinarySensor(coordinator, "dark_forced", "dark_forced", "mdi:lightbulb-off"),
    ])

class ChristmasLightsBinarySensor(CoordinatorEntity, BinarySensorEntity):
    _attr_has_entity_name = True

    def __init__(self, coordinator, key, trans_key, icon):
        super().__init__(coordinator)
        self._key = key
        self._attr_translation_key = trans_key
        self._attr_icon = icon
        self._attr_unique_id = f"{coordinator.entry.entry_id}_{key}"
        self._attr_device_info = coordinator.device_info

    @property
    def is_on(self):
        return bool(self.coordinator.data.get(self._key, False))