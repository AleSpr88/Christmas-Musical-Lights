<p align="center">
  <img src="https://githubusercontent.com" alt="Logo" width="180">
</p>

# 🎄 Christmas Musical Lights

![Release](https://shields.io)
![HACS](https://shields.io)

Home Assistant custom integration for the **Christmas Musical Lights** DIY ESP32 controller (6-channel PWM lights + chiptune holiday melodies). Supports both **English** and **Italian** interfaces.

---

## ✨ Features

* **Lights & Effects Control:** Master power switch, global PWM dimmer (`0–100%`), and 5 idle lighting effects (*Fixed*, *Sequential Wave*, *Odd/Even Alternating*, *Breathing*, *Progressive Fill*).
* **6-Channel Individual Mode:** Configure each channel separately for *Idle* (`OFF`, `Fixed ON`, `FX`) and *Playback* (`OFF`, `Fixed ON`, `To the Beat`) states.
* **Music Player:** Start/stop continuous playback, select among 6 classic Christmas chiptune tracks, and adjust buzzer volume (`0–100%`).
* **Hardware & Schedule Status:** Toggle the onboard Wi-Fi status LED (`GPIO 2`) and monitor active *Forced Quiet* and *Forced Dark* schedules via binary sensors.
* **Local Polling:** Fast 5-second local status updates with automatic firmware version reporting.

---

## 🏠 Installation via HACS

1. Open **HACS** in Home Assistant.
2. Click the **3 dots** in the top right corner and select **Custom repositories**.
3. Paste `https://github.com` and select **Integration** as the category.
4. Search for **Christmas Musical Lights** in HACS and click **Download**.
5. Restart Home Assistant.
6. Go to **Settings → Devices & Services → Add Integration**, search for **Christmas Musical Lights**, and enter your ESP32 IP address and Web Password.

---

## 🔧 Manual Installation

1. Download or clone this repository.
2. Copy the `custom_components/christmas_musical_lights` folder into your Home Assistant `config/custom_components/` directory.
3. Restart Home Assistant and add the integration from **Settings → Devices & Services**.

---

## 🇮🇹 Note Rapide (Italiano)

* **Installazione HACS:** Aggiungi questo repository (`https://github.com`) come *Repository personalizzato* di tipo **Integrazione** in HACS, scarica il componente e riavvia Home Assistant.
* **Configurazione:** Da **Impostazioni → Dispositivi e servizi → Aggiungi integrazione**, cerca **Christmas Musical Lights** e inserisci l'indirizzo IP della centralina ESP32 e la parola chiave configurata.
* **Aggiornamenti:** Ogni nuova *Release* pubblicata su GitHub verrà rilevata automaticamente da HACS per l'aggiornamento con un clic.
