import aiohttp
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.core import callback
from .const import DOMAIN, CONF_HOST, CONF_PASSWORD

async def validate_connection(host: str, password: str) -> bool:
    url = f"http://{host}/api/ha/state?k={password}"
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, timeout=5) as resp:
                return resp.status == 200
    except Exception:
        return False

class ChristmasLightsConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        errors = {}
        if user_input is not None:
            host = user_input[CONF_HOST].strip()
            password = user_input[CONF_PASSWORD].strip()
            if await validate_connection(host, password):
                return self.async_create_entry(
                    title="Christmas Musical Lights",
                    data={CONF_HOST: host, CONF_PASSWORD: password},
                )
            errors["base"] = "cannot_connect"

        schema = vol.Schema({
            vol.Required(CONF_HOST): str,
            vol.Required(CONF_PASSWORD): str,
        })
        return self.async_show_form(step_id="user", data_schema=schema, errors=errors)

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return ChristmasLightsOptionsFlow(config_entry)

class ChristmasLightsOptionsFlow(config_entries.OptionsFlow):
    def __init__(self, config_entry):
        self.config_entry = config_entry

    async def async_step_init(self, user_input=None):
        errors = {}
        current_host = self.config_entry.options.get(CONF_HOST, self.config_entry.data.get(CONF_HOST, ""))
        current_pass = self.config_entry.options.get(CONF_PASSWORD, self.config_entry.data.get(CONF_PASSWORD, ""))

        if user_input is not None:
            host = user_input[CONF_HOST].strip()
            password = user_input[CONF_PASSWORD].strip()
            if await validate_connection(host, password):
                return self.async_create_entry(
                    title="",
                    data={CONF_HOST: host, CONF_PASSWORD: password},
                )
            errors["base"] = "cannot_connect"

        schema = vol.Schema({
            vol.Required(CONF_HOST, default=current_host): str,
            vol.Required(CONF_PASSWORD, default=current_pass): str,
        })
        return self.async_show_form(step_id="init", data_schema=schema, errors=errors)