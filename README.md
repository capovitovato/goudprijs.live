# Goudprijs.live: site bijwerken

## Bestanden
- `build.py`: bouwt de hele site in de map `dist` (22 pagina's, sitemap, robots.txt, cookiebanner).
- `update_price.py`: haalt de actuele prijs op en roept `build.py` aan.
- `.github/workflows/prijs.yml`: laat GitHub dit automatisch doen en zet de site in Cloudflare Pages.

## Instellingen (bovenaan build.py)
- `DOMEIN`, `SITE`, `EMAIL`: staan al goed.
- `ADSENSE_CLIENT`: vul je AdSense-id in (`ca-pub-...`) zodra je bent goedgekeurd.
- `COOKIEBANNER`: `True` gebruikt de ingebouwde banner. Zet op `False` als je de toestemmingstool van Google gebruikt.

## Handmatig bouwen (optioneel)
    python build.py 111.65            # prijs zelf opgeven, tijd wordt automatisch gezet
    python update_price.py            # prijs automatisch ophalen

## Secrets in GitHub (Settings > Secrets and variables > Actions)
- `CLOUDFLARE_API_TOKEN`
- `CLOUDFLARE_ACCOUNT_ID`
