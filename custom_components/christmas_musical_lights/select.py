from homeassistant.components.select import SelectEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from .const import (
    DOMAIN,
    EFFECT_OPTIONS,
    TRACK_OPTIONS,
    IDLE_CH_OPTIONS,
    PLAY_CH_OPTIONS,
)

async def async_setup_entry(hass, entry, async_add_entities):
    coordinator = hass.data[DOMAIN][entry.entry_id]
    entities = [
        ChristmasLightsEffectSelect(coordinator),
        ChristmasLightsTrackSelect(coordinator),
    ]
    for ch in range(6):
        entities.append(ChristmasLightsChannelSelect(coordinator, ch, is_play=False))
        entities.append(ChristmasLightsChannelSelect(coordinator, ch, is_play=True))
    async_add_entities(entities)

class ChristmasLightsEffectSelect(CoordinatorEntity, SelectEntity):
    _attr_has_entity_name = True
    _attr_translation_key = "effect_mode"
    _attr_icon = "mdi:sparkles"
    _attr_options = EFFECT_OPTIONS

    def __init__(self, coordinator):
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.entry.entry_id}_effect_mode"
        self._attr_device_info = coordinator.device_info

    @property
    def current_option(self):
        idx = int(self.coordinator.data.get("effect_mode", 0))
        return EFFECT_OPTIONS[idx] if 0 <= idx < len(EFFECT_OPTIONS) else EFFECT_OPTIONS[0]

    async def async_select_option(self, option: str):
        idx = EFFECT_OPTIONS.index(option)
        await self.coordinator.send_command(f"effect_mode={idx}")

class ChristmasLightsTrackSelect(CoordinatorEntity, SelectEntity):
    _attr_has_entity_name = True
    _attr_translation_key = "track"
    _attr_icon = "mdi:music-note"
    _attr_options = TRACK_OPTIONS

    def __init__(self, coordinator):
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.entry.entry_id}_track"
        self._attr_device_info = coordinator.device_info

    @property
    def current_option(self):
        idx = int(self.coordinator.data.get("current_song", 0))
        return TRACK_OPTIONS[idx] if 0 <= idx < len(TRACK_OPTIONS) else TRACK_OPTIONS[0]

    async def async_select_option(self, option: str):
        idx = TRACK_OPTIONS.index(option)
        await self.coordinator.send_command(f"track={idx}")

class ChristmasLightsChannelSelect(CoordinatorEntity, SelectEntity):
    _attr_has_entity_name = True
    _attr_icon = "mdi:led-strip-variant"

    def __init__(self, coordinator, channel: int, is_play: bool):
        super().__init__(coordinator)
        self._ch = channel
        self._is_play = is_play
        mode_prefix = "play" if is_play else "idle"
        self._attr_translation_key = f"{mode_prefix}_ch"
        self._attr_translation_placeholders = {"ch": str(channel + 1)}
        self._attr_options = PLAY_CH_OPTIONS if is_play else IDLE_CH_OPTIONS
        self._attr_unique_id = f"{coordinator.entry.entry_id}_{mode_prefix}_ch_{channel}"
        self._attr_device_info = coordinator.device_info

    @property
    def current_option(self):
        key = "play_channels" if self._is_play else "idle_channels"
        ch_str = str(self.coordinator.data.get(key, "222200"))
        val = int(ch_str[self._ch]) if len(ch_str) > self._ch else 0
        return self._attr_options[val] if 0 <= val <= 2 else self._attr_options[0]

    async def async_select_option(self, option: str):
        val = self._attr_options.index(option)
        param = "play_ch" if self._is_play else "idle_ch"
        await self.coordinator.send_command(f"{param}={self._ch}&val={val}")