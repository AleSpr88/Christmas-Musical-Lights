from homeassistant.components.number import NumberEntity, NumberMode
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .const import DOMAIN

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([
        ChristmasLightsNumber(coordinator, "dimmer", "dimmer", "mdi:brightness-6"),
        ChristmasLightsNumber(coordinator, "volume", "volume", "mdi:volume-high"),
    ])

class ChristmasLightsNumber(CoordinatorEntity, NumberEntity):
    _attr_has_entity_name = True

    def __init__(self, coordinator, key, trans_key, icon):
        super().__init__(coordinator)
        self._key = key
        self._attr_translation_key = trans_key
        self._attr_icon = icon
        self._attr_unique_id = f"{coordinator.entry.entry_id}_{key}"
        self._attr_device_info = coordinator.device_info
        self._attr_native_min_value = 0
        self._attr_native_max_value = 100
        self._attr_native_step = 1
        self._attr_native_unit_of_measurement = "%"
        self._attr_mode = NumberMode.SLIDER

    @property
    def native_value(self):
        return float(self.coordinator.data.get(self._key, 100))

    async def async_set_native_value(self, value: float):
        await self.coordinator.send_command(f"{self._key}={int(value)}")