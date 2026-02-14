# RS_PROJEKT

## Opis projekta

Aplikacija **Kinophile** predstavlja raspodijeljeni sustav za online rezervaciju kino karata.  
Korisnici mogu odabrati grad među ponuđenim opcijama, zatim kino i film koji se trenutno prikazuje te rezervirati kartu za željenu projekciju.

Sustav je podijeljen na više samostalnih servisa:

- Servis za prijavu i registraciju korisnika  
- Servis za gradove
- Servis za filmove
- Servis za kina, dvorane i projekcije   
- Servis za rezervacije  


Svaki servis implementiran je kao zaseban mikroservis izrađen pomoću **FastAPI** frameworka te pokrenut unutar vlastitog **Docker** kontejnera.  
Za rad s bazom podataka koristi se **SQLAlchemy**.

---

## Funkcionalnosti

Aplikacija omogućuje:

- Registraciju korisnika  
- Prijavu korisnika  
- Odabir grada  
- Pregled kina unutar odabranog grada  
- Pregled filmova i projekcija  
- Rezervaciju sjedala  
- Pregled vlastitih rezervacija  

---

## Pokretanje aplikacije

### Pokretanje mikroservisa

U glavnom direktoriju projekta pokrenuti:

```bash
docker-compose up --build
```

Ova naredba builda i pokreće sve mikroservise u Docker kontejnerima.

---

### Pokretanje sučelja

Unutar direktorija sučelja potrebno je instalirati ovisnosti i pokrenuti aplikaciju:

```bash
pip install -r requirements.txt
python sučelje/main.py
```
