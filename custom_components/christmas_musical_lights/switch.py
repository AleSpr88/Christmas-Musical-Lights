from homeassistant.components.switch import SwitchEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .const import DOMAIN

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([
        ChristmasLightsSwitch(coordinator, "lights_on", "lights_on", "lights_on", "mdi:string-lights"),
        ChristmasLightsSwitch(coordinator, "playlist_enabled", "playlist_enabled", "playlist_enabled", "mdi:playlist-music"),
        ChristmasLightsSwitch(coordinator, "playing", "play", "playing", "mdi:play-pause"),
        ChristmasLightsSwitch(coordinator, "wifi_led", "wifi_led", "wifi_led", "mdi:led-on"),
    ])

class ChristmasLightsSwitch(CoordinatorEntity, SwitchEntity):
    _attr_has_entity_name = True

    def __init__(self, coordinator, state_key, cmd_key, trans_key, icon):
        super().__init__(coordinator)
        self._state_key = state_key
        self._cmd_key = cmd_key
        self._attr_translation_key = trans_key
        self._attr_icon = icon
        self._attr_unique_id = f"{coordinator.entry.entry_id}_{state_key}"
        self._attr_device_info = coordinator.device_info

    @property
    def is_on(self):
        return bool(self.coordinator.data.get(self._state_key, False))

    async def async_turn_on(self, **kwargs):
        await self.coordinator.send_command(f"{self._cmd_key}=1")

    async def async_turn_off(self, **kwargs):
        await self.coordinator.send_command(f"{self._cmd_key}=0")