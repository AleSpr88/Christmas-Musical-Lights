from datetime import timedelta
import logging
import aiohttp
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.helpers.entity import DeviceInfo
from .const import DOMAIN, CONF_HOST, CONF_PASSWORD

_LOGGER = logging.getLogger(__name__)
PLATFORMS = ["switch", "number", "select", "binary_sensor"]

class ChristmasLightsCoordinator(DataUpdateCoordinator):
    def __init__(self, hass: HomeAssistant, entry: ConfigEntry):
        self.entry = entry
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=5),
        )

    @property
    def host(self) -> str:
        return self.entry.options.get(CONF_HOST, self.entry.data[CONF_HOST])

    @property
    def password(self) -> str:
        return self.entry.options.get(CONF_PASSWORD, self.entry.data[CONF_PASSWORD])

    @property
    def device_info(self) -> DeviceInfo:
        fw = self.data.get("fw_version", "v0.7") if self.data else "v0.7"
        return DeviceInfo(
            identifiers={(DOMAIN, self.entry.entry_id)},
            name="Christmas Musical Lights",
            manufacturer="DIY ESP32",
            model="90s Christmas Controller (6 Channels + Audio)",
            sw_version=fw,
            configuration_url=f"http://{self.host}",
        )

    async def _async_update_data(self):
        url = f"http://{self.host}/api/ha/state?k={self.password}"
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=5) as resp:
                    if resp.status != 200:
                        raise UpdateFailed(f"HTTP {resp.status}")
                    return await resp.json()
        except Exception as err:
            raise UpdateFailed(f"ESP32 connection error: {err}") from err

    async def send_command(self, params: str):
        url = f"http://{self.host}/api/ha/set?k={self.password}&{params}"
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=5) as resp:
                    if resp.status == 200:
                        self.async_set_updated_data(await resp.json())
        except Exception as err:
            _LOGGER.error("Error sending command to ESP32: %s", err)

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    coordinator = ChristmasLightsCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()

    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = coordinator
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_on_unload(entry.add_update_listener(update_listener))
    return True

async def update_listener(hass: HomeAssistant, entry: ConfigEntry):
    await hass.config_entries.async_reload(entry.entry_id)

async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        hass.data[DOMAIN].pop(entry.entry_id)
    return unload_ok