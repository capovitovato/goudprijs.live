#!/usr/bin/env python3
"""Haalt de actuele goudprijs op, rekent die om naar euro per gram en bouwt de site opnieuw.

Bronnen (gratis, zonder sleutel):
  - Goud in dollar per troy ounce: https://api.gold-api.com/price/XAU
  - Wisselkoers EUR/USD van de ECB: eurofxref-daily.xml

Gebruik:  python update_price.py
Daarna upload je de map 'dist' naar je hosting."""
import json, os, subprocess, sys, urllib.request, xml.etree.ElementTree as ET

OZ = 31.1035
GOLD_URL = "https://api.gold-api.com/price/XAU"
ECB_URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"
HERE = os.path.dirname(os.path.abspath(__file__))

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "goudprijs-updater/1.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return r.read()

def parse_eurusd(xml_bytes):
    for el in ET.fromstring(xml_bytes).iter():
        if el.attrib.get("currency") == "USD":
            return float(el.attrib["rate"])
    raise ValueError("USD-koers niet gevonden in ECB-bestand")

def parse_gold_usd(json_bytes):
    return float(json.loads(json_bytes)["price"])

def eur_per_gram(usd_per_oz, eurusd):
    return usd_per_oz / eurusd / OZ

def main():
    try:
        usd_oz = parse_gold_usd(fetch(GOLD_URL))
        eurusd = parse_eurusd(fetch(ECB_URL))
    except Exception as e:
        sys.exit(f"Prijs ophalen mislukt, site niet aangepast: {e}")
    price = eur_per_gram(usd_oz, eurusd)
    # Veiligheidscontrole: sla onzin over, zodat er nooit een foute prijs online komt
    if not (20 < price < 1000):
        sys.exit(f"Onwaarschijnlijke prijs ({price:.2f} euro/gram), site niet aangepast")
    print(f"Goud: {usd_oz:.2f} USD/oz, EUR/USD {eurusd:.4f} -> {price:.2f} euro per gram")
    subprocess.run([sys.executable, os.path.join(HERE, "build.py"), f"{price:.2f}"], check=True)

if __name__ == "__main__":
    main()
