# 1. Pajautāt varoņa vārdu.
# 2. Pajautāt sākuma enerģiju no 50 līdz 100 (vesels skaitlis).
# 3. Pajautāt koeficientu no 0.1 līdz 0.9 (daļskaitlis).
# 4. Izrēķināt enerģiju: sākuma enerģija reiz koeficients.
# 5. Izrēķināt pilnu darbību skaitu: cik pilnu desmitu ir enerģijā.
# 6. Izrēķināt atlikumu: cik enerģijas paliek pāri pēc pilnajām darbībām.
# 7. Parādīt varoņa vārdu un enerģiju.
# 8. Parādīt pilnu darbību skaitu un atlikumu.

sakuma_energija = 50
koeficients = 0.2
energija = sakuma_energija * koeficients
pilnu_darbibu_skaits = energija // 10
atlikums = energija % 10

print("energija:", energija)
print("pilnu_darbibu_skaits:", pilnu_darbibu_skaits)
print("atlikums:", atlikums)


