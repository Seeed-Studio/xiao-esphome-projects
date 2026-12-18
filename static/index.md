# XIAO ESPHome Projects

Welcome to XIAO ESPHome Projects! This page provides firmware for IoT projects using Seeed Studio XIAO boards and ESPHome. Pick a project from the searchable list below and install firmware directly to your device via browser.

<div class="xep-app">
<style>
.xep-app{max-width:820px;margin:0 auto;font-size:15px}
.xep-search-wrap{position:relative}
.xep-search{width:100%;box-sizing:border-box;padding:12px 40px 12px 14px;font-size:16px;border:1px solid #8a97a3;border-radius:8px;background:#fff;color:#111}
.xep-search:focus{outline:2px solid #2c7be5;outline-offset:1px;border-color:#2c7be5}
.xep-search-wrap::after{content:"\1F50D";position:absolute;right:12px;top:50%;transform:translateY(-50%);pointer-events:none;opacity:.6}
.xep-drop{position:absolute;z-index:30;left:0;right:0;top:calc(100% + 4px);background:#fff;border:1px solid #8a97a3;border-radius:8px;max-height:340px;overflow-y:auto;box-shadow:0 8px 24px rgba(0,0,0,.18)}
.xep-opt{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 14px;cursor:pointer;border-bottom:1px solid #e6eaee}
.xep-opt:last-child{border-bottom:none}
.xep-opt.active,.xep-opt:hover{background:#eef4fc}
.xep-opt-name{color:#111;font-weight:600}
.xep-opt-board{flex:none;font-size:12px;color:#4a5a6a;background:#e8edf2;border-radius:10px;padding:2px 9px;white-space:nowrap}
.xep-empty{padding:12px 14px;color:#555}
.xep-detail{margin-top:22px;border:1px solid #b6c0ca;border-radius:10px;padding:18px 20px;background:rgba(255,255,255,.92)}
.xep-detail h2{margin:0 0 4px 0;font-size:20px;color:#111}
.xep-board{display:inline-block;font-size:12px;color:#4a5a6a;background:#e8edf2;border-radius:10px;padding:2px 10px;margin-bottom:10px}
.xep-desc{margin:8px 0 10px;color:#333}
.xep-features{margin:0 0 14px 0;padding-left:20px;color:#333}
.xep-features li{margin:3px 0}
.xep-notes{margin:4px 0 14px 0;padding:10px 14px;border:1px solid #e0a800;border-left:4px solid #e0a800;border-radius:8px;background:#fff8e1}
.xep-notes-head{font-weight:700;color:#7a5a00;margin-bottom:2px}
.xep-notes ul{margin:0;padding-left:18px;color:#5c4500}
.xep-notes li{margin:3px 0}
.xep-install-label{font-weight:700;color:#111;margin:12px 0 6px 0}
.xep-actions{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin-top:4px}
.xep-docs{display:inline-block;margin-top:14px;font-size:14px}
.xep-srcnote{margin:12px 0 4px 0;padding:10px 14px;border:1px dashed #8a97a3;border-radius:8px;color:#333;background:rgba(232,237,242,.5)}
@media (max-width:600px){.xep-opt-name{font-size:14px}.xep-opt-board{display:none}}
</style>
<div class="xep-search-wrap">
<input id="xep-search" class="xep-search" type="text" placeholder="Search projects, boards or features..." autocomplete="off" spellcheck="false" aria-label="Search projects">
<div id="xep-drop" class="xep-drop" hidden></div>
</div>
<div id="xep-detail" class="xep-detail"><p style="margin:0;color:#555">Select a project from the list above to see its description and install options.</p></div>
</div>

<script>
var XEP_REPO = "https://github.com/Seeed-Studio/xiao-esphome-projects";
var XEP_PROJECTS = [
{name:"XIAO 2 Channel Wi-Fi AC Energy Meter", board:"XIAO ESP32-C6", desc:"Dual-channel electricity meter based on BL0939.", features:["High-precision measurement of current, voltage, and power."], docs:"projects/xiao_2_channel_wifi_ac_energy_meter", variants:[{label:"ESPHome", manifest:"firmware/wifi_ac_energy_meter.manifest.json"}]},
{name:"XIAO Soil Moisture Monitor", board:"XIAO ESP32-C6", desc:"Soil moisture monitor with three-color LED feedback.", features:["Supports manual calibration","Energy-saving deep sleep","Ideal for flower pots or planters"], docs:"projects/xiao-soil-moisture-monitor", variants:[{label:"ESPHome", manifest:"firmware/xiao-soil-moisture.manifest.json"}]},
{name:"Seeed Studio IoT Button", board:"XIAO ESP32-C6", desc:"Multifunctional IoT button supporting ESPHome (Wi-Fi).", features:["Single, double, and long press actions","RGB LED feedback","Light sleep after 2 minutes."], docs:"projects/seeedstudio-iot-button", variants:[{label:"ESPHome", manifest:"firmware/seeedstudio-iot-button.manifest.json"}]},
{name:"Seeed Studio IoT Button V2", board:"XIAO ESP32-C6", desc:"Enhanced IoT button supporting ESPHome (Wi-Fi) and Zigbee (Arduino).", features:["Single, double, and long press actions","RGB LED feedback; battery monitoring; red/blue LEDs","Deep sleep after 2 minutes","Home Assistant or Zigbee integration"], docs:"projects/seeedstudio-iot-button", variants:[{label:"ESPHome", manifest:"firmware/seeedstudio-iotbutton-v2.manifest.json"}, {label:"Arduino Zigbee", manifest:"firmware/Seeed_IoT_Button_Zigbee_V2.manifest.json"}]},
{name:"XIAO Smart IR Mate", board:"XIAO ESP32-C3", desc:"Infrared remote control companion for smart home devices.", features:["Supports IR remote control, RGB LED feedback, vibration, and touch/button actions for smart home integration."], docs:"projects/xiao_smart_ir_mate", variants:[{label:"ESPHome", manifest:"firmware/xiao-smart-ir-mate.manifest.json"}]},
{name:"XIAO 24GHz mmWave", board:"XIAO ESP32-C6", desc:"Presence detection and battery-powered operation using a 24GHz mmWave radar sensor with deep sleep support.", features:["Presence detection","Deep sleep","Battery monitoring"], docs:"projects/xiao_24ghz_mmwave", variants:[{label:"ESPHome", manifest:"firmware/xiao-24ghz-mmwave.manifest.json"}]},
{name:"Seeed Studio MR60BHA2 60GHz mmWave Sensor Kit", board:"XIAO ESP32-C6", desc:"60GHz mmWave radar sensor kit for non-contact vital signs monitoring (presence, heart rate, respiratory rate).", features:["Presence detection","Real-time heart rate and respiratory rate","Distance measurement, target counting","Home Assistant integration"], docs:"projects/seeedstudio-mr60bha2-kit", variants:[{label:"ESPHome", manifest:"firmware/seeedstudio-mr60bha2-kit.manifest.json"}]},
{name:"Seeed Studio MR60FDA2 60GHz mmWave Sensor Kit", board:"XIAO ESP32-C6", desc:"60GHz mmWave radar sensor kit for fall detection and presence monitoring.", features:["Fall detection alerts","Configurable install parameters (height/threshold/sensitivity)","Home Assistant integration"], docs:"projects/seeedstudio-mr60fda2-kit", variants:[{label:"ESPHome", manifest:"firmware/seeedstudio-mr60fda2-kit.manifest.json"}]},
{name:"XIAO W5500 Ethernet Adapter V1.2", board:"XIAO ESP32-S3 Plus", desc:"Bluetooth proxy device based on W5500.", features:["Wide-range Bluetooth device detection","PoE power supply support."], docs:"projects/xiao-w5500-ethernet-adapter", variants:[{label:"ESPHome", manifest:"firmware/seeed-esp32-poe.manifest.json"}]},
{name:"Seeed Studio 2 Channel Relay", board:"XIAO ESP32-C3", desc:"Dual-channel relay module based on XIAO ESP32-C3 for wireless control of AC appliances.", features:["Independent control of two loads","Wi-Fi connectivity","Seamless Home Assistant integration."], docs:"projects/seeedstudio-2-channel-relay", variants:[{label:"ESPHome", manifest:"firmware/seeed-2-channel-relay.manifest.json"}]},
{name:"Seeed Studio 6 Channel Relay", board:"XIAO ESP32-C6", desc:"Six-channel relay module based on XIAO ESP32-C6 for wireless control of multiple AC appliances.", features:["Independent control of six loads","Wi-Fi connectivity","Seamless Home Assistant integration."], docs:"projects/seeedstudio-6-channel-relay", variants:[{label:"ESPHome", manifest:"firmware/seeed-6-channel-relay.manifest.json"}]},
{name:"XIAO ESP32-C5 Zigbee Router (ESP-IDF)", board:"XIAO ESP32-C5", desc:"ESP-IDF Zigbee router firmware for XIAO ESP32-C5, tested with Home Assistant ZHA.", features:["Extends a Zigbee network as a router","Standalone native ESP-IDF project","One-click browser install from release firmware"], notes:["Enable permit-join on your Zigbee coordinator before the first boot. A factory-new device starts joining automatically and retries every 10 seconds while joining is not available.","If this board was previously paired with another coordinator, hold BOOT for 8 seconds to clear the old pairing (or erase the flash/NVS) before joining a new network.","Installing replaces the board's current firmware \u2014 use a XIAO ESP32-C5 dedicated to the Zigbee router role.","To enter download mode before flashing: hold BOOT, tap RESET, then release BOOT."], docs:"projects/xiao-esp32-c5-zigbee-router", variants:[{label:"ESP-IDF", manifest:"firmware/xiao-esp32c5-zigbee-router.manifest.json"}]},
{name:"XIAO ESP32-C5 USB OpenThread RCP (ESP-IDF)", board:"XIAO ESP32-C5", desc:"Native USB radio firmware for XIAO ESP32-C5, used with OpenThread Border Router on a host such as Home Assistant OS.", features:["XIAO supplies the Thread radio; OTBR runs on the host","Standalone native ESP-IDF project","One-click browser install from release firmware"], notes:["After flashing, the board acts only as a Thread radio: the OpenThread Border Router (OTBR) runs on a host such as Home Assistant OS connected over USB. See the project README for host setup.","Flashing replaces the board's current application \u2014 save anything you need first.","To enter download mode before flashing: hold BOOT, tap RESET, then release BOOT."], docs:"projects/xiao-esp32-c5-openthread-rcp", variants:[{label:"ESP-IDF", manifest:"firmware/xiao-esp32c5-openthread-rcp.manifest.json"}]},
{name:"XIAO Soil Moisture Monitor over Zigbee", board:"XIAO ESP32-C6", desc:"Zigbee-only alternative firmware for the XIAO Soil Moisture Monitor: no Wi-Fi, API or MQTT.", features:["Probe voltage, calibrated relative moisture, native battery reporting","Logical status color light (green/yellow/red) in ZHA","Deep-sleep scheduling (15 min / 1 h / 8 h by soil state)"], docs:"projects/xiao-soil-moisture-monitor/zigbee", variants:[{label:"ESPHome", manifest:"firmware/xiao-soil-zigbee.manifest.json"}]}
];
(function () {
  var input = document.getElementById("xep-search");
  var drop = document.getElementById("xep-drop");
  var detail = document.getElementById("xep-detail");
  var matches = [];
  var active = -1;
  function hay(p) {
    return (p.name + " " + p.board + " " + p.desc + " " + p.features.join(" ")).toLowerCase();
  }
  function filter(q) {
    q = q.trim().toLowerCase();
    if (!q) { return XEP_PROJECTS.slice(); }
    return XEP_PROJECTS.filter(function (p) { return hay(p).indexOf(q) !== -1; });
  }
  function optionRow(p, i) {
    var row = document.createElement("div");
    row.className = "xep-opt" + (i === active ? " active" : "");
    var name = document.createElement("span");
    name.className = "xep-opt-name";
    name.textContent = p.name;
    var board = document.createElement("span");
    board.className = "xep-opt-board";
    board.textContent = p.board + (p.source ? " \u00b7 source" : "");
    row.appendChild(name); row.appendChild(board);
    row.addEventListener("mousedown", function (e) { e.preventDefault(); select(i); });
    return row;
  }
  function renderDrop() {
    drop.innerHTML = "";
    if (!matches.length) {
      var empty = document.createElement("div");
      empty.className = "xep-empty";
      empty.textContent = "No matching project.";
      drop.appendChild(empty);
    } else {
      matches.forEach(function (p, i) { drop.appendChild(optionRow(p, i)); });
    }
    drop.hidden = false;
  }
  function esc(s) {
    var d = document.createElement("div"); d.textContent = s; return d.innerHTML;
  }
  function select(i) {
    var p = matches[i];
    if (!p) { return; }
    input.value = p.name;
    drop.hidden = true;
    var html = "<h2>" + esc(p.name) + "</h2>";
    html += "<span class='xep-board'>" + esc(p.board) + "</span>";
    html += "<p class='xep-desc'>" + esc(p.desc) + "</p><ul class='xep-features'>";
    p.features.forEach(function (f) { html += "<li>" + esc(f) + "</li>"; });
    html += "</ul>";
    if (p.notes) {
      html += "<div class='xep-notes'><div class='xep-notes-head'>Before you install</div><ul>";
      p.notes.forEach(function (n) { html += "<li>" + esc(n) + "</li>"; });
      html += "</ul></div>";
    }
    if (p.variants.length) {
      p.variants.forEach(function (v) {
        html += "<div class='xep-install-label'>" + esc(v.label) + "</div><div class='xep-actions'>";
        html += "<esp-web-install-button manifest='" + v.manifest + "'></esp-web-install-button></div>";
      });
    } else {
      html += "<div class='xep-srcnote'>This project is built from source \u2014 there is no browser installer for it. See the project documentation linked below for build and flash instructions.</div>";
    }
    html += "<a class='xep-docs' href='" + XEP_REPO + "/tree/main/" + p.docs + "' target='_blank' rel='noopener'>Project documentation on GitHub</a>";
    detail.innerHTML = html;
  }
  function move(dir) {
    if (drop.hidden || !matches.length) { return; }
    active = (active + dir + matches.length) % matches.length;
    renderDrop();
    var el = drop.children[active];
    if (el && el.scrollIntoView) { el.scrollIntoView({ block: "nearest" }); }
  }
  input.addEventListener("input", function () { matches = filter(input.value); active = matches.length ? 0 : -1; renderDrop(); });
  input.addEventListener("focus", function () { matches = filter(input.value); active = matches.length ? 0 : -1; renderDrop(); });
  input.addEventListener("blur", function () { setTimeout(function () { drop.hidden = true; }, 150); });
  input.addEventListener("keydown", function (e) {
    if (e.key === "ArrowDown") { e.preventDefault(); move(1); }
    else if (e.key === "ArrowUp") { e.preventDefault(); move(-1); }
    else if (e.key === "Enter") { e.preventDefault(); if (active >= 0) { select(active); } }
    else if (e.key === "Escape") { drop.hidden = true; }
  });
  document.addEventListener("click", function (e) {
    if (!drop.hidden && !drop.contains(e.target) && e.target !== input) { drop.hidden = true; }
  });
})();
</script>
<script type="module" src="https://unpkg.com/esp-web-tools@10/dist/web/install-button.js?module"></script>

## Installation Notes

- Ensure your browser supports Web Serial (e.g., Chrome or Edge).
- Connect your XIAO board to your computer via USB.
- Enter the XIAO bootloader if the board is not detected: hold BOOT, tap RESET, then release BOOT.
- Search for your project above and click its install button to flash the firmware.
- For issues or feedback, visit our [GitHub repository](https://github.com/Seeed-Studio/xiao-esphome-projects) or open an issue.
