import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

## import potrzebnych bibliotek


wydatki_wojskowe = pd.read_csv('military_expenditure.csv', skiprows=4)
metadane = pd.read_csv('Metadata_Country.csv')
# wczytujemy dane, pomijamy 4 pierwsze wiersze (skiprows=4) bo te wiersze sa puste w tych danych banku światowego


dane_polaczone = pd.merge(wydatki_wojskowe, metadane[['Country Code', 'Region']], on='Country Code')
# łączymy dane o wydatkach wojskowych z metadanymi krajów
# do tabeli 'wydatki_wojskowe' dołączamy kolumnę 'Region' z tabeli metadane
# łączymy oba zbiory po wspólnej kolumnie 'Country Code'
# wtedy każdy kraj ma przypisany swój region
# 'on' określa kolumnę, po której następuje łączenie (merge) tabel
# w tym przypadku 'Country Code'
# czyli wiersze z tym samym kodem kraju zostają dopasowane do siebie

panstwa_wszystkie = dane_polaczone.dropna(subset=['Region'])
# Usuwamy wiersze, w których brakuje informacji o regionie
# 'subset' wskazuje, że sprawdzana jest tylko kolumna 'Region'
# dzięki temu zostają wyłącznie państwa
# funkcja dropna(subset=['Region']) usuwa wiersze w których w kolumnie 'Region' występuje brak danych


rok_analizy = '2024'
#wybieramy rok 2024


ranking_wydatkow = panstwa_wszystkie[['Country Name', rok_analizy]].dropna()
# tworzymy data frame do 'rankingu' wydatków wojskowych
# wybieramy nazwę kraju oraz wartość wydatków w analizowanym roku
# następnie usuwamy obserwacje z brakującymi danymi


najwieksze_wydatki = ranking_wydatkow.sort_values(by=rok_analizy, ascending=False).head(10)
# sortujemy kraje według wydatków wojskowych w analizowanym roku
# czy rosnąco=false (malejąco)

print(f"kraje wydające na wojsko najwięcej w {rok_analizy} roku")
print(najwieksze_wydatki)
# i wybieramy 10 państw o najwyższych wydatkach

#####teraz jako % pkb

wydatki_pkb = pd.read_csv('military_expenditure_gdp.csv', skiprows=4)
wydatki_pkb_polaczone = pd.merge(
    wydatki_pkb,
    metadane[['Country Code', 'Region']],
    on='Country Code'
)

panstwa_pkb = wydatki_pkb_polaczone.dropna(subset=['Region'])
ranking_pkb = panstwa_pkb[['Country Name', rok_analizy]].dropna()

najwieksze_wydatki_pkb = ranking_pkb.sort_values(
    by=rok_analizy,
    ascending=False
).head(10)
print(f"kraje wydające najwięcej na wojsko pod względem % pkb w {rok_analizy}")
print(najwieksze_wydatki_pkb)


###############
# teraz największy wzrost
#############

rok_start = '2018'
rok_koniec = '2024'
# ustalamy lata które będziemy porównywać

analiza_wzrostu = panstwa_wszystkie[['Country Name', rok_start, rok_koniec]].dropna()
# tworzymy tabelę do obliczeń, wybierając tylko kraje, które mają dane
# zarówno w roku początkowym, jak i końcowym, i usuwamy obserwacje z brakami danych

analiza_wzrostu['Wzrost_%'] = ((
    (analiza_wzrostu[rok_koniec] - analiza_wzrostu[rok_start]) / analiza_wzrostu[rok_start]) * 100)
# mnozymy przez 100 żeby mieć wynik procentowy


najwiekszy_wzrost = analiza_wzrostu.sort_values(by='Wzrost_%', ascending=False)
# sortujemy kraje malejąco według wydatków wojskowych w analizowanym roku
# czy rosnąco=false


print(f"kraje o największym względnym wzroście ({rok_start} - {rok_koniec}")
print(najwiekszy_wzrost[['Country Name', 'Wzrost_%']].round(2).head(10))
#round() zaokrągla wynik do 2 miejsc po przecinku, head wyświetla 10 pierwszych




#statystyki opisowe dla kontynentów

dane_do_grupowania = panstwa_wszystkie[['Region', rok_analizy]].dropna()
# Tworzymy tabelę do grupowania, wybierając tylko kolumny 'Region' i wydatki w analizowanym roku
# Usuwamy wiersze z brakującymi danymi


statystyki_kontynentow = dane_do_grupowania.groupby('Region')[rok_analizy].describe()
# grupujemy dane według 'kontynentów'' i obliczamy podstawowe statystyki opisowe
# describe() zapewnia liczbę obserwacji, średnią, odchylenie standardowe, min, max, kwartyle
# w tym przypadku dane są grupowane po kolumnie 'Region',
# czyli wszystkie kraje z tego samego regionu trafiają do jednej grupy


#były problemy z wyświetlenień tabeli, więc musimy zmienić parametry w pythonie

pd.set_option('display.max_columns', None)
#'display.max_columns = None' powoduje, że przy wyświetlaniu data frame nie będzie ograniczenia liczby
# widocznych kolumn


pd.set_option('display.width', 1000)
# 'display.width = 1000' powoduje, że szerokość wyświetlania tabeli w konsoli wynosi 1000 znaków
# dzięki temu wiersze tabeli nie będą się zawijały w konsoli


print(f"Statystyki opisowe dla kontynentów dla roku {rok_analizy}")
print(statystyki_kontynentow)


# które kraje mają zero wydatków

kraje_z_zerem = panstwa_wszystkie[panstwa_wszystkie['2024'] == 0]
# bierzemy państwa które w roku 2024 mają wydatki na wojsko wynoszące 0


print("kraje z wydatkami na wojsko wynoszące 0")
print(kraje_z_zerem[['Country Name', 'Region', '2024']])
# wyświetlamy ich nazwy oraz region
# wyszła panama, islandia i kostaryka i rzeczywiście te państwa nie posiadają sił zbrojnych
# ale wenezuela posiada, dlatego musimy ją usunąc


kraje_do_usuniecia = ['Venezuela, RB']
# lista krajów, które chcemy wykluczyć z całej analizy


dane_polaczone = dane_polaczone[~dane_polaczone['Country Name'].isin(kraje_do_usuniecia)]
# isin(kraje_do_usuniecia) tworzy serię wartości True/False gdzie True oznacza, że dany wiersz
# dotyczy kraju z listy kraje_do_usuniecia, ~ to operator negacji który odwraca True na False i False na True
# instrukcja dane_polaczone[] zostawia tylko te wiersze które nie znajdują się na liście do usunięcia


### przejście do wykresów


# ustawienia wyglądu wykresów
sns.set(style="whitegrid")
# 'whitegrid' dodaje siatkę do wykresu dla lepszej czytelności

plt.figure(figsize=(14, 6))
# tworzymy nowy wykrs o rozmiarze 14x6


# 10 największych wydatków w usd wykres 1
plt.subplot(1, 2, 1)  # 1 wiersz, 2 kolumny, pierwszy wykres
# dwa rysunki w jednym oknie
sns.barplot(#wykes słupkowy
    x=rok_analizy,
    y='Country Name',
    data=najwieksze_wydatki, # dataFrame z top 10 wydatkami w USD
    palette='Reds_r', # wybór kolorów
    hue = 'Country Name' # hue zapewnia odcienie różne dla różnych krajów

)
plt.title(f'10 krajów według wydatków wojskowych ({rok_analizy})')
plt.xlabel('Wydatki (USD)')
plt.ylabel('Kraj')

# największe wydatki jako % PKB wykres 2
plt.subplot(1, 2, 2)  # 1 wiersz, 2 kolumny, drugi wykres
sns.barplot(
    x=rok_analizy,
    y='Country Name',
    data=najwieksze_wydatki_pkb,
    palette='Blues_r',
    hue='Country Name'

)
plt.title(f'Top 10 krajów według wydatków (% PKB) ({rok_analizy})')
plt.xlabel('Wydatki (% PKB)')
plt.ylabel('Kraj')

plt.tight_layout()  # automatycznie dopasowuje przestrzeń między wykresami
plt.show()




#wczytanie PKB i populacji i dzietnosci i wydatków jako % i bezrobocia

pkb_df = pd.read_csv('gdp.csv', skiprows=4)[['Country Code', '2024']]
pkb_df.columns = ['Country Code', 'PKB_2024']
# wczytujemy dane o PKB i wybieramy tylko kolumny 'Country Code' i '2024'
# zmieniamy nazwy kolumn dla czytelnosci



pop_df = pd.read_csv('population.csv', skiprows=4)[['Country Code', '2024']]
pop_df.columns = ['Country Code', 'Populacja_2024']
# Wczytujemy dane o populacji i wybieramy tylko kolumny 'Country Code' i '2024'
# zmieniamy nazwy kolumn dla czytelnosci


wydatki_pkb_2024 = wydatki_pkb[['Country Code', rok_analizy]].copy()
wydatki_pkb_2024.columns = ['Country Code', 'wydatki_%_PKB_2024']
# copy() służy do utworzenia niezależnej kopii danych dzięki temu zmiany dokonane w nowej tabeli
# nie wpływają na oryginalny data frame


dzietnosc_2023=pd.read_csv('fertility_rate.csv',skiprows=4)[['Country Code','2023']]
dzietnosc_2023.columns = ['Country Code', 'dzietnosc_2023']
# tutaj 2023 bo akurat z tego roku były ostatnie dane, a dzietność jest w miarę stalbina
# to znaczy nie zmienia się drastycznie z roku na rok, więc zmiana roku o 1 nie jest problemem


bezrobocie=pd.read_csv('bezrobocie.csv', skiprows=4)[['Country Code','2024']]
bezrobocie.columns=['Country Code', 'bezrobocie']

tabela_analiza = pd.merge(panstwa_wszystkie, pkb_df, on='Country Code')
tabela_analiza = pd.merge(tabela_analiza, pop_df, on='Country Code')
tabela_analiza = pd.merge(tabela_analiza,wydatki_pkb_2024,on='Country Code')
tabela_analiza = pd.merge(tabela_analiza,dzietnosc_2023, on='Country Code')
tabela_analiza = pd.merge(tabela_analiza,bezrobocie, on='Country Code')
# łączymy oczyszczoną tabelę państw z danymi o PKB, populacji, wydatkach jako % pkb, dzietność i bezrobocia w 2024 roku


tabela_analiza = tabela_analiza.dropna(subset=['PKB_2024', 'Populacja_2024','wydatki_%_PKB_2024','dzietnosc_2023','bezrobocie'])
# usuwamy wiersze w których brakuje danych



kor_pkb = tabela_analiza['2024'].corr(tabela_analiza['PKB_2024'])
kor_pop = tabela_analiza['2024'].corr(tabela_analiza['Populacja_2024'])
kor_dziet=tabela_analiza['2024'].corr(tabela_analiza['dzietnosc_2023'])
kor_bezrobocie=tabela_analiza['2024'].corr(tabela_analiza['bezrobocie'])
kor_pkb2 = tabela_analiza['wydatki_%_PKB_2024'].corr(tabela_analiza['PKB_2024'])
kor_pop2 = tabela_analiza['wydatki_%_PKB_2024'].corr(tabela_analiza['Populacja_2024'])
kor_dziet2=tabela_analiza['wydatki_%_PKB_2024'].corr(tabela_analiza['dzietnosc_2023'])
kor_bezrobocie2=tabela_analiza['wydatki_%_PKB_2024'].corr(tabela_analiza['bezrobocie'])



# obliczamy współczynnik korelacji Pearsona między wydatkami wojskowymi, wydatkami jako % pkb
# a wcześniej wczytanymi danymi żeby zobaczyć korelację między tymi zmiennymi


print(f"Korelacja Wydatki vs PKB: {round(kor_pkb,2)}")
print(f"Korelacja Wydatki vs Populacja: {round(kor_pop,2)}")
print(f"Korelacja Wydatki vs dzietnosc: {round(kor_dziet,2)}")
print(f"Korelacja Wydatki vs bezrobocie: {round(kor_bezrobocie,2)}")

print(f"Korelacja Wydatki jako % PKB vs pkb: {round(kor_pkb2,2)}")
print(f"Korelacja Wydatki jako % PKB vs Populacja: {round(kor_pop2,2)}")
print(f"Korelacja Wydatki jako % PKB vs dzietnosc: {round(kor_dziet2,2)}")
print(f"Korelacja Wydatki jako % PKB vs bezrobocie: {round(kor_bezrobocie2,2)}")
#wszystko zaokrąglamy do 2 miejsc po przecinku



#### Dzietność wykres

plt.figure(figsize=(10, 6))

sns.regplot(
    x=tabela_analiza['dzietnosc_2023'],
    y=tabela_analiza['2024'] / 1_000_000_000,
    line_kws={'color': 'red'})

# Rysujemy wykres punktowy wraz z dopasowaną regresją

plt.title('Związek między dzietnością a wydatkami na wojsko (2024)', fontsize=14)
plt.xlabel('liczba dzieci na kobietę')
plt.ylabel('Wydatki na wojsko (miliardy USD)')
plt.grid(True)
#siatka dla czytelności

plt.show()



### Wykres wydatki vs PKB

plt.figure(figsize=(10, 6))

sns.regplot(
    x=tabela_analiza['PKB_2024']/ 1_000_000_000,
    y=tabela_analiza['2024'] / 1_000_000_000,
    line_kws={'color': 'red'}
)


plt.title('Związek między PKB a wydatkami na wojsko (2024)', fontsize=14)
plt.xlabel('PKB (miliardy usd)')
plt.ylabel('Wydatki na wojsko (miliardy usd)')
plt.grid(True)



plt.show()

### Wykres wydatki vs populacja
plt.figure(figsize=(10, 6))

sns.regplot(
    x=tabela_analiza['Populacja_2024'],
    y=tabela_analiza['2024'] / 1_000_000_000,
    line_kws={'color': 'red'}
)

plt.title('Związek między populacją a wydatkami na wojsko (2024)', fontsize=14)
plt.xlabel('liczba ludności w danym państwie')
plt.ylabel('Wydatki na wojsko (miliardy usd)')
plt.grid(True)
plt.show()



### Wykres wydatki vs bezrobocie

plt.figure(figsize=(10, 6))

sns.regplot(
    x=tabela_analiza['bezrobocie'],
    y=tabela_analiza['2024'] / 1_000_000_000,
    line_kws={'color': 'red'})

plt.title('Związek między bezrobociem a wydatkami na wojsko (2024)', fontsize=14)
plt.xlabel('procent bezrobotnych')
plt.ylabel('Wydatki na wojsko (miliardy USD)')
plt.grid(True)
plt.tight_layout()

plt.show()


### Wykres wydatki jako % PKB a bezrobocie

plt.figure(figsize=(10, 6))

sns.regplot(
    x=tabela_analiza['bezrobocie'],
    y=tabela_analiza['wydatki_%_PKB_2024'],
    line_kws={'color': 'red'})

plt.title('Związek między bezrobociem a wydatkami na wojsko ', fontsize=14)
plt.xlabel('procent bezrobotnych')
plt.ylabel('Wydatki na wojsko jako % PKB')
plt.grid(True)

plt.show()

#zauważamy że brakuje Ukrainy, więc dodamy ją ręcznie


dodanie_ukrainy = {
    'Country Name': 'Ukraine',
    'Country Code': 'UKR',
    '2024': 65_500_000_000,
    'PKB_2024': 190_000_000_000,
    'Populacja_2024': 37_000_000,
    'wydatki_%_PKB_2024': 34.48,
    'dzietnosc_2023': 1.1,
    'bezrobocie': 14.3}
# uzupełniamy ręcznie dane dla Ukrainy


tabela_analiza = pd.concat([tabela_analiza, pd.DataFrame([dodanie_ukrainy])], ignore_index=True)
# pd.concat służy do łączenia tabel pandas, u nas dołączamy do istniejącej tabela_analiza
# wiersz z danymi Ukrainy
# dane Ukrainy są najpierw zamieniane na tymczasową tabelę data frame
# a następnie doklejane na końcu głównej tabeli
# ignore_index=True powoduje ponowne ponumerowanie wierszy w tabeli




plt.figure(figsize=(10, 6))

sns.regplot(
    x=tabela_analiza['bezrobocie'],
    y=tabela_analiza['wydatki_%_PKB_2024'],
    line_kws={'color': 'red'})

plt.title('Związek między bezrobociem a wydatkami na wojsko (2024)', fontsize=14)
plt.xlabel('procent bezrobotnych')
plt.ylabel('Wydatki na wojsko jako % PKB')
plt.grid(True)
plt.tight_layout()
plt.show()


### Raport zbiorczy dla kontynentów

raport_kontynenty = tabela_analiza.groupby('Region').agg({
    '2024': ['sum', 'mean'],               # suma i średnia wydatków w USD
    'wydatki_%_PKB_2024': 'mean',          # średni udział wydatków jako % PKB
    'PKB_2024': 'sum',                     # całkowite PKB regionu
    'dzietnosc_2023': 'mean',              # średnia dzietność
    'bezrobocie': 'mean'                   # średnie bezrobocie
     })
# grupujemy kolumny według regionu
# agg umożiwia dodanie funkcji dla każdej z grupy


raport_kontynenty.columns = [
    'suma wydatków',
    'średnie wydatki',
    'średni udział wydatków jako % PKB',
    'suma PKB (w mld usd)',
    'średnia dzietność',
    'średnie bezrobocie']
# zmieniamy nazwy kolumn

raport_kontynenty['suma PKB (w mld usd)'] = raport_kontynenty['suma PKB (w mld usd)'] / 1_000_000_000
# dzielimy sumę PKB przez mld dla lepszej czytelności

print("Zbiorczy raport dla kontynentów")
print(raport_kontynenty)


### Raport dla poszczególnych krajów

kraje_wybrane = [
    'Russian Federation',
    'United States',
    'China',
    'Poland',
    'Ukraine']
#wybieramy poszczególne kraje


tabela_kraje = tabela_analiza[tabela_analiza['Country Name'].isin(kraje_wybrane)]
#wybieramy z tabela_analiza te kraje, które są w liście kraje_wybrane


raport_kraje = tabela_kraje.groupby('Country Name').agg({
    '2024': 'sum',                          # wydatki na wojskowo
    'wydatki_%_PKB_2024': 'sum',            # % PKB
    'PKB_2024': 'sum',                      # PKB
    'dzietnosc_2023': 'sum',                # dzietność
    'bezrobocie': 'sum'                     # bezrobocie
})
print(raport_kraje)
