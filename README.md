# Empathy

Empathy on alusta, jossa ideat ja vuorovaikutus kohtaavat. Täällä tallennetaan keskustelujen ydinkohdat, workflow’n oivallukset ja projektin kasvun hetket – kaikki avoimesti ja yhteisön luettavaksi.

## Rakenne

Projektissa on mm. seuraavat kansiot ja tiedostot:
- `client/` — Obsidian-lukija ja Docker-client
- `persistence/` — Muistin hallinta, workflowt ja varastointi
- `services/` — API-, chat- ja voice-palvelut, monitorointi, ylläpito
- `tests/` — Yksikkötestit
- `.github/workflows/ci.yml.txt` — CI-konfiguraatio
- `.env` — Ympäristömuuttujat

## Käyttö

1. Asenna riippuvuudet:  
   `pip install -r requirements.txt`
2. Määritä `.env`-tiedosto tarvittavilla avaimilla
3. Voit ajaa pääohjelman:  
   `python main.py`

## Contributing

Toivotamme kontribuutiot tervetulleiksi – tee rohkeasti issueita ja PR:itä!

---

Lisätietoja ja dokumentaatiota löydät projektin tiedostoista ja kansioista.# empathy
