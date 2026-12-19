> [!WARNING]
> **DEPRECATED & CONSOLIDATED:** This integration has been merged into **[FaserF/ha-grocery-hub](https://github.com/FaserF/ha-grocery-hub)** (unified Grocery Hub & simulated digital *Bl�tterkatalog* for REWE, EDEKA/Netto, Lidl + Lidl Plus, ALDI Nord/S�d, Norma & PENNY).
> Existing configuration entries are **automatically migrated and disabled** on startup by `grocery_hub`. Please install **Grocery Hub** instead.

<!-- readme:header-start -->
<!-- ha-marketplace:exclude-start -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=03a9f4&height=200&section=header&text=EDEKA%20Offers&fontSize=44&fontColor=ffffff&fontAlignY=40&desc=Home%20Assistant%20integration%20for%20EDEKA%20weekly%20offers%20%26%20Bonus%20deals.%20Connects%20to%20the%20offic...&descAlignY=68&descSize=18" alt="EDEKA Offers Banner" width="100%">
</p>
<!-- ha-marketplace:exclude-end -->

# EDEKA Offers

<!-- ha-marketplace:exclude-start -->
[![CI](https://github.com/FaserF/ha-edeka/actions/workflows/ci.yml/badge.svg)](https://github.com/FaserF/ha-edeka/actions/workflows/ci.yml)
[![Downloads (Current release)](https://img.shields.io/github/downloads/FaserF/ha-edeka/latest/edeka.zip?label=Downloads%20(Current%20release)&style=flat-square)](https://github.com/FaserF/ha-edeka/releases)
[![GitHub Release](https://img.shields.io/github/v/release/FaserF/ha-edeka?style=flat-square)](https://github.com/FaserF/ha-edeka/releases)
[![License](https://img.shields.io/github/license/FaserF/ha-edeka.svg?style=flat-square)](LICENSE)
[![Home Assistant Marketplace (fka HACS)](https://img.shields.io/badge/HA-Marketplace-blue.svg?style=flat-square)](https://my.home-assistant.io/redirect/marketplace_repository/?repository=FaserF/ha-edeka&category=integration)
[![Add to Home Assistant](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=edeka)
[![Documentation](https://img.shields.io/badge/docs-Astro_Starlight-blue.svg?style=flat-square)](https://faserf.github.io/ha-edeka/)
<!-- ha-marketplace:exclude-end -->

Home Assistant integration for EDEKA weekly offers & Bonus deals. Connects to the official EDEKA Mobile API with auto-discovery, location-based market detection, and anti-ban protection.

## 🧭 Quick Links

| | | | |
| :--- | :--- | :--- | :--- |
| [📖 Docs](https://faserf.github.io/ha-edeka/) | [✨ Features](#-features) | [📦 Installation](#-installation) | [🐛 Issues](https://github.com/FaserF/ha-edeka/issues) |
| [🏠 All HA Projects](https://fabiseitz.de/ha) | [🤝 Contributing](#-contributing) | [❤️ Support](#-support-this-project) | [📄 License](#-license) |
<!-- readme:header-end -->

<!-- readme:docs-start -->
## 📖 Documentation & Guides

> Browse the interactive documentation UI at **[https://faserf.github.io/ha-edeka/](https://faserf.github.io/ha-edeka/)** — featuring full-text search, dark/light mode, configuration guides, and FAQ.

[🛡️ Security](https://faserf.github.io/ha-edeka/security/)
<!-- readme:docs-end -->

<!-- readme:custom-start -->
<div align="center">
  <h1>EDEKA Offers (for Home Assistant) 🛒</h1>
  <p><strong>A secure, robust Home Assistant integration that fetches weekly offers and market status for your local EDEKA market directly from the official EDEKA Web API.</strong></p>

<!-- ha-marketplace:exclude-start -->
<!-- ha-marketplace:exclude-end -->
</div>

---

## 🧭 Quick Links

| | | | |
| :--- | :--- | :--- | :--- |
| [✨ Features](#-features) | [📦 Installation](#-installation) | [⚙️ Configuration](#️-configuration) | [🛠️ Options](#️-options-flow) |
| [🧑‍💻 Development](#-development) | [💖 Credits](#-credits--acknowledgements) | [📄 License](#-license) | |

### Why use this integration?

Instead of scraping public HTML pages (which constantly break) or using generic web frames, this integration connects directly to the official EDEKA Web API. Using curl_cffi for browser impersonation, it fetches structured, high-fidelity offer and market data in real-time.

---

### 🛒 Supermarket Family & Deals Hub

Check out our full collection of Home Assistant supermarket integrations and the multi-store aggregator:

| Repository | Description |
| :--- | :--- |
| 🏷️ [**Grocery Deals (ha-grocery-deals)**](https://github.com/FaserF/ha-grocery-deals) | **Smart multi-store price comparison hub (aggregates all 5 integrations)** |
| 🔴 [**ha-penny**](https://github.com/FaserF/ha-penny) | PENNY digital receipts (eBons) & loyalty points |
| 🔴 [**ha-rewe**](https://github.com/FaserF/ha-rewe) | REWE weekly offers, bonus points, coupons & product filters |
| 🔵 [**ha-lidl**](https://github.com/FaserF/ha-lidl) | Lidl Plus weekly offers, coupons & digital receipts |
| ⚪ [**ha-aldi**](https://github.com/FaserF/ha-aldi) | ALDI Süd & ALDI Nord weekly flyers & brochures |
| 🔴 [**ha-norma**](https://github.com/FaserF/ha-norma) | Norma weekly store discounts & flyer offers |

---

It groups all sensors under a single market device and implements advanced lock-serialisation, random jitter delays, and backoffs to keep your setup stable and prevent rate-limiting.

## ✨ Features

- **🛒 Offers Sensor**:
  - Reports the **number of current weekly discounted items** as its state.
  - Attributes include: `national` (`true` if nationwide fallback offers, `false` if local market flyer offers), titles, base prices, active discount prices, categories, and direct links to product images.

> [!WARNING]
> **Offers Limitation — Local Store Offers vs. National Fallback**
>
> - **Local Market Flyer Offers**: If an individual EDEKA merchant/franchise store has digitized their local weekly offers in the EDEKA Web API, all items (typically 100–300+ items) are returned and the sensor attribute `national` is set to `false`.
> - **National Fallback (20 items)**: Some independent merchants do not publish their local store flyers into the central web API. In this case, the EDEKA API returns `national: true` with a fallback set of exactly 20 nationwide campaign offers (the sensor's `national` attribute will be `true`).

- **📸 EDEKA / PAYBACK Loyalty Card QR Code Entity (`image`)**:
  - A dynamic 400x400 PNG QR Code entity rendering your EDEKA App / PAYBACK card barcode number for scanning directly at the checkout.
- **📱 Dedicated EDEKA Account Device**:
  - Grouped under a dedicated **EDEKA Account (DE)** device with direct link to your PAYBACK web portal.

> [!WARNING]
> **eBons (receipts) and Coupons are currently NOT supported.**
> EDEKA's personal data endpoints require an OAuth2 access token issued exclusively by the official EDEKA iOS/Android App (via Keycloak). The `KEYCLOAK_IDENTITY` web session cookie does **not** grant access to these endpoints. Until a compatible token exchange is discovered, those sensors will always show `0 items` / `Keine Kassenbons`.

<!-- -->

> [!NOTE]
> **NETTO Marken-Discount & API Version Note**
>
> - **NETTO Marken-Discount**: Although part of the EDEKA Group, NETTO Marken-Discount operates on separate API infrastructure outside the EDEKA B2C Web API (`b2c-gw.api.edeka`) and is out of scope for `ha-edeka`.
> - **Offers API (`v1.0.5+`)**: Versions `v1.0.5+` use `/v2/offers/mobile` (replacing legacy `/eh/service/eh/offers`). If you see `404` on `/eh/service/eh/offers`, please ensure you are running `v1.0.5` or newer.

- **🏪 Market Status Sensor** *(disabled by default)*:
  - Reports **Open / Closed** based on real-time business hours from the market's profile.
  - Attributes include: address, ZIP code, city, phone number, GPS coordinates, opening hours for all weekdays, and available in-store services (e.g. Payback, EDEKA App Coupons).
  - Works with all EDEKA market formats: **EDEKA Center (E-Center)**, **EDEKA Express / Xpress**, **EDEKA City Markt**, and standard regular/franchise stores.

> [!NOTE]
> The **Market Status Sensor** is disabled by default. Enable it in **Settings › Devices & Services › EDEKA › Entities** if you want to use it.

- **🔍 Location-Based Auto-Discovery**:
  - On startup, the integration automatically searches for nearby EDEKA markets based on your Home Assistant home location (ZIP code / city name).
  - If a market is found within the configured radius and not yet set up, a **discovery notification** will appear in the UI for easy one-click setup.

- **🛡️ Rate-Limiting & Anti-Ban Protections**:
  - **First-Fetch Optimisation**: Skips jitter sleep on initial setup so the first refresh completes instantly.
  - **Lock Queueing**: A domain-wide lock ensures concurrent updates (e.g., after a reboot) run sequentially.
  - **Random Jitter**: Introduces a 5–30 second delay between requests.
  - **Restart-Resistance**: Saves parsed data to HA storage cache to survive restarts without hitting the API. Re-fetches if market details are missing.
  - **Exponential Backoff**: Backs off for up to 24 hours on 403 or 429 errors.

- **⚙️ Device-Based Grouping**:
  - All sensors and button entities are automatically grouped under a main EDEKA Market device.
  - **Market Visit Button**: The device registry provides a dynamic configuration URL that takes you straight to your specific market's offers page.

- **🎛️ Manual Force Update** *(disabled by default)*:
  - A **Force Update** button entity allows manually triggering an API update on demand.

- **🔍 Diagnostic Downloads**:
  - Full support for Home Assistant UI Diagnostics with sensitive data automatically redacted.

## ❤️ Support This Project

> I maintain this integration in my **free time alongside my regular job** — debugging, building features, and keeping the API integration updated.
>
> **This project is and will always remain 100% free.**
>
> Donations are completely voluntary — but they help me stay motivated and dedicate more time to maintaining open-source tools!

<div align="center">


</div>

---

## 🔌 Recommended Hardware & Ecosystem Links

| Device / Service | Integration Use Case | Link |
| :--- | :--- | :--- |
| **Home Assistant Green & Offizielle Smart-Home-Hardware** | Empfohlene Hardware-Basis für lokale Home Assistant Integrationen | [Offizielle Geräte-Seite →](https://fabiseitz.de/go/ha-hardware) |
| **Home Assistant Connect ZBT-1 (Zigbee / Thread)** | Lokales Zigbee2MQTT, ZHA & Matter-over-Thread Funknetz | [Offizielle Geräte-Seite →](https://fabiseitz.de/go/ha-zigbee) |

<!-- ha-marketplace:exclude-start -->
## 📦 Installation

### Home Assistant Marketplace (fka HACS) (Recommended)

This integration is fully compatible with [HACS](https://hacs.xyz/).

1. Open Home Assistant Marketplace (fka HACS) in Home Assistant.
2. Click on the three dots in the top right corner and select **Custom repositories**.
3. Add `FaserF/ha-edeka` with category **Integration**.
4. Search for "EDEKA Offers".
5. Install and restart Home Assistant.


### Manual Installation

1. Download the latest release zip file.
2. Extract the `custom_components/edeka` folder into your Home Assistant's `custom_components` directory.
3. Restart Home Assistant.
<!-- ha-marketplace:exclude-end -->

## ⚙️ Configuration

1. Navigate to **Settings › Devices & Services** in Home Assistant.
2. Click **Add Integration** and search for **EDEKA Offers**.


3. Enter your ZIP code, city name, or a direct **Market ID** to search for your local EDEKA market.
4. Select your specific market from the dropdown list.
5. Submit to create the device and entities.

> [!TIP]
> **How to find your Market ID manually (e.g. if automatic search is rate-limited):**
>
> 1. Go to [edeka.de/marktsuche.jsp](https://www.edeka.de/marktsuche.jsp) and search for your local store.
> 2. Click on your store to view its market page.
> 3. The **Market ID** can be found in the URL (e.g., `https://www.edeka.de/eh/nord/e-center-8001860/...` -> Market ID is `8001860`) or in the store details.
> 4. Enter this numeric ID directly into the integration setup to bypass the market search!

## 🔐 EDEKA / PAYBACK Login *(optional)*

Connecting your EDEKA account currently enables **one** additional feature:

- **📸 EDEKA / PAYBACK Loyalty Card QR Code**: Displays a live, scannable QR Code entity on your Home Assistant dashboard for scanning at the store checkout.

> [!WARNING]
> **Current Limitations — eBons & Coupons**
>
> EDEKA's personal data endpoints are protected by native-app authentication:
>
> - **eBons (receipts)** and **Coupons** require a proprietary, user-specific OAuth2 access token issued only by the official EDEKA iOS/Android App via Keycloak — it is **not** the `KEYCLOAK_IDENTITY` web session cookie.
> - The `KEYCLOAK_IDENTITY` cookie authenticates a *web browser session*, not a native app user session with the required `cheers-app.edeka.de` scope.
> - Until a compatible token exchange endpoint is discovered, the `Activated Coupons`, `Available Coupons`, and `Last Receipt` sensors will always show `0 items` / `Keine Kassenbons`.

Without account credentials, the integration operates in public mode and fetches weekly offers and market status.

---

### Option 1: PAYBACK / EDEKA Barcode Only *(simplest — 10 seconds)*

If you only want the **Checkout QR Code**:

1. Open the official **EDEKA App** or **PAYBACK App**, or check your physical **PAYBACK / EDEKA Card**.
2. Copy the **barcode number** (printed under the barcode or in the app).
3. In Home Assistant, go to **Settings > Devices & Services > EDEKA Offers > Options**.
4. Select **Configure EDEKA / PAYBACK Account**.
5. Paste your card barcode number into **EDEKA / PAYBACK Card Barcode Number**.
6. Submit. A new **Loyalty Card QR Code (`image`)** entity appears under the **EDEKA Account (DE)** device.

---

### Option 2: Session Token *(currently no additional benefit)*

A Session Token field exists in the integration for future use. At this time it does **not** unlock eBons or Coupons (see limitation above). You can skip this step.

<details>
<summary>How to extract the <code>KEYCLOAK_IDENTITY</code> cookie anyway (for future use / debugging)</summary>

1. Open [https://login.edeka/app__PROT_74__ in your browser and log in.
2. Press **F12** → **Application** tab (Chrome/Edge) or **Storage** tab (Firefox).
3. Under **Cookies** → `https://login.edeka`, find **`KEYCLOAK_IDENTITY`**.
4. Copy its full value (`eyJ...`) and paste it as Session Token in Home Assistant.

</details>

---

## 🛠️ Options Flow & Account Features

You can easily configure or update the integration at any time:

1. Go to **Settings > Devices & Services > EDEKA Offers**.
2. Click **Configure** (Options).
3. Choose an action:
   - **⚙️ Save settings**: Update update interval (1–24 hours).
   - **💳 Configure EDEKA / PAYBACK Account**: Add or update your Loyalty Card number, Session Token, or Auto-Activation preference.
   - **🚪 Log out / Remove Account Data**: Clears account credentials and removes the Account Device.

## 🃏 Lovelace Cards

The community has built dedicated cards to display Edeka discounts beautifully in your dashboard.

### Custom Discounts Card

A dedicated Lovelace card maintained by the community:


---

## 🧑‍💻 Development

### Ruff Linter

Ensure formatting and import order matches:

```bash
ruff check . --fix
```

### Type Checking

Ensure all files pass strict type checking:

```bash
mypy .
```

### Testing

Run the automated test suite:

```bash
pytest
```

## 💖 Credits & Acknowledgements

This integration relies on reverse-engineering work and community research from the following projects:

- **[ByteSizedMarius/edekarse-engineering](https://github.com/ByteSizedMarius/edekarse-engineering)**: For mapping out the EDEKA mobile API and providing Go/Python wrappers.
- **[foo-git/edeka-discounts](https://github.com/foo-git/edeka-discounts)**: For endpoint structures and headers.
- **[torbenpfohl/edeka-discounts](https://github.com/torbenpfohl/edeka-discounts)**: For API research and documentation.

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
<!-- readme:custom-end -->

<!-- readme:install-start -->
<!-- ha-marketplace:exclude-start -->
## 📦 Installation

### Home Assistant Marketplace (fka HACS) (Recommended)

1. Open **Home Assistant Marketplace** (or **HACS**) in Home Assistant.
2. Search for **ha-edeka** (or add `https://github.com/FaserF/ha-edeka` as a custom repository).
3. Download the integration and restart Home Assistant.
4. Add the integration via **Settings → Devices & Services → Add Integration** (`edeka`).

> 💡 **Browse all FaserF Home Assistant integrations & add-ons:** [https://fabiseitz.de/ha](https://fabiseitz.de/ha)

<!-- ha-marketplace:exclude-end -->
<!-- readme:install-end -->

<!-- readme:support-start -->
## ❤️ Support This Project

> I maintain this project in my **free time** — bug hunting, new features, and testing on real hardware. Every donation helps keep open-source projects independent and 100% free.

<div align="center">

[![GitHub Sponsors](https://img.shields.io/badge/Sponsor%20on-GitHub-%23EA4AAA?style=for-the-badge&logo=github-sponsors&logoColor=white)](https://github.com/sponsors/FaserF)&nbsp;&nbsp;
[![PayPal](https://img.shields.io/badge/Donate%20via-PayPal-%2300457C?style=for-the-badge&logo=paypal&logoColor=white)](https://paypal.me/FaserF)

</div>

More sponsorship options: [https://fabiseitz.de/sponsor.html](https://fabiseitz.de/sponsor.html)
<!-- readme:support-end -->

<!-- readme:footer-start -->
## 🤖 Autonomous Agent Commands

Interact with `faserf-hermes-agent[bot]` in issues and pull requests:

- `@faserf-hermes-agent review` — Request an on-demand automated code review.
- `@faserf-hermes-agent resolve` — Request autonomous investigation and bugfix PR generation.
- `@faserf-hermes-agent help` — Display supported commands and capabilities.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome via the [issues page](https://github.com/FaserF/ha-edeka/issues).

## 📄 License

Distributed under the [MIT License](LICENSE).
<!-- readme:footer-end -->
