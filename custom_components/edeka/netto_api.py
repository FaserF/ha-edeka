"""Client for Netto Marken-Discount weekly offers and store lookup."""

from __future__ import annotations

import logging
import re
from typing import Any

from curl_cffi import requests

_LOGGER = logging.getLogger(__name__)

_NETTO_STORE_SEARCH_URLS = (
    "https://www.netto-online.de/INTERSHOP/rest/WFS/NETTO-Online-Site/netto/stores",
    "https://www.netto-online.de/api/stores/search",
)
_NETTO_OFFERS_URL = "https://www.netto-online.de/angebote"
_PRICE_RE = re.compile(r"(\d+[.,]\d{2})")
_CARD_RE = re.compile(
    r'<article[^>]*class="[^"]*product[^"]*"[^>]*>(.*?)</article>',
    re.S | re.I,
)
_TITLE_RE = re.compile(r'class="[^"]*product__title[^"]*"[^>]*>\s*([^<]+)<', re.I)
_PRICE_TAG_RE = re.compile(
    r'class="[^"]*product__current-price[^"]*"[^>]*>\s*([^<]+)<', re.I
)
_IMG_RE = re.compile(r'<img[^>]+src="([^"]+)"', re.I)


class NettoAPIClient:
    """Client for Netto Marken-Discount (EDEKA Group) stores and offers."""

    def market_search(self, query: str) -> list[dict[str, Any]]:
        """Search Netto Marken-Discount stores by ZIP or city."""
        q = query.strip()
        for base_url in _NETTO_STORE_SEARCH_URLS:
            try:
                resp = requests.get(
                    base_url,
                    params={"postalCode": q, "q": q},
                    impersonate="chrome",
                    timeout=15.0,
                )
                if resp.status_code != 200:
                    continue
                payload = resp.json()
                raw_stores = (
                    payload.get("elements")
                    or payload.get("stores")
                    or (payload if isinstance(payload, list) else [])
                )
                markets: list[dict[str, Any]] = []
                for store in raw_stores:
                    sid = str(
                        store.get("id")
                        or store.get("storeId")
                        or store.get("uuid")
                        or ""
                    ).strip()
                    if not sid:
                        continue
                    markets.append(
                        {
                            "id": f"netto_{sid}",
                            "name": str(
                                store.get("name") or f"Netto Marken-Discount ({q})"
                            ),
                            "contact": {
                                "address": {
                                    "street": str(store.get("street") or ""),
                                    "city": {
                                        "name": str(store.get("city") or q),
                                        "zipCode": str(
                                            store.get("postalCode")
                                            or store.get("zip")
                                            or q
                                        ),
                                    },
                                }
                            },
                            "url": "https://www.netto-online.de/angebote",
                        }
                    )
                if markets:
                    return markets
            except Exception as err:  # noqa: BLE001
                _LOGGER.debug("Netto store lookup failed on %s: %s", base_url, err)

        slug = re.sub(r"[^a-zA-Z0-9_-]+", "_", q).strip("_") or "default"
        return [
            {
                "id": f"netto_{slug}",
                "name": f"Netto Marken-Discount ({q})",
                "contact": {
                    "address": {"street": "", "city": {"name": q, "zipCode": q}}
                },
                "url": _NETTO_OFFERS_URL,
            }
        ]

    def get_offers(self, market_id: str) -> dict[str, Any]:
        """Fetch current Netto Marken-Discount offers."""
        resp = requests.get(_NETTO_OFFERS_URL, impersonate="chrome", timeout=25.0)
        resp.raise_for_status()
        html = resp.text
        offers: list[dict[str, Any]] = []
        for match in _CARD_RE.finditer(html):
            block = match.group(1)
            title_m = _TITLE_RE.search(block)
            if not title_m:
                continue
            title = " ".join(title_m.group(1).split())
            price_m = _PRICE_TAG_RE.search(block)
            price_str = price_m.group(1).strip() if price_m else ""
            price_num = 0.0
            if num_m := _PRICE_RE.search(price_str):
                price_num = float(num_m.group(1).replace(",", "."))
            img_m = _IMG_RE.search(block)
            offers.append(
                {
                    "titel": title,
                    "preis": price_num,
                    "category": "Netto Marken-Discount",
                    "bild_app": img_m.group(1) if img_m else "",
                    "national": True,
                    "market_id": market_id,
                }
            )
        return {"offers": offers}
