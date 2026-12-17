# Enerģijas darbību skaits

## Ievade

1. Pajautāt varoņa vārdu.
2. Pajautāt sākotnējās enerģijas daudzumu no 50 līdz 100
3. Pajautāt koeficientu no 0.1 līdz 0.9

## Apstrāde

4. Izrēķināt enerģijas daudzumu: enerģija reizināts ar koeficientu
5. Izrēķināt cik pilnu desmitu ir enerģijas daudzumā
6. Izrēķināt atlikumu: cik enerģijas paliek pāri

## Izvade

7. Parādīt varoņa vārdu un sākotnējo enerģijas daudzumu
8. Parādīt cik pilnas darbības var veikt un cik enerģijas paliek pāri

| Mainīgais | Tips | Ko glabā |
|---|---|---|
| varona_vards | str | varoņa vārds no input() |
| sakuma_energija | int | enerģijas daudzums no input() |
| koeficients | float | koeficients no input() |
| energija | float | sakuma_energija reiz koeficients |
| pilnu_darbibu_skaits | float | energija dalīts ar 10 |
| atlikums | float | enerģija mīnuss (pilnu darbību skaits reiz 10)  |

- `energija = sakuma_energija * koeficients`
- `pilnu_darbibu_skaits = energija // 10`
- `atlikums = energija % 10`

| Tests | sakuma_energija | koeficients | energija | pilnu_darbibu_skaits | atlikums |
|---|---|---|---|---|---|
| mazs | 50 | 0.2 | 10.0 | 1.0 | 0.0 |
| vidējs | 75 | 0.4 | 30.0 | 3.0 | 0.0 |
| liels | 100 | 0.65 | 65.0 | 6.0 | 5.0 |
# Formulu vērts pārbaudīt, jo tā var ātri pamanīt ja formula ir nepareizi uzrakstīta