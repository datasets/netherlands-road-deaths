# Fact sheet (excluded from DataHub sync)
Print everything below with one paste, from the dataset folder:

```
python3 - <<'E'
import csv
L=lambda n:list(csv.DictReader(open('data/'+n)))
T={(r['traveller'],int(r['year'])):r for r in L('by-traveller.csv')}; Y=range(1996,2026)
n=lambda t,y:int(T[t,y]['deaths'])
for t in ('All road users','Cyclists','People in cars'): print(t,[(y,n(t,y)) for y in Y])
tot=sorted((n('All road users',y),y) for y in Y); print('lowest total',tot[:3],'; fall 1996-2013 %',round(100*(1-tot[0][0]/n('All road users',1996))),'; years at or above 2025:',[y for y in Y if n('All road users',y)>=n('All road users',2025)])
print('rise since 2014 %',round(100*(n('All road users',2025)/n('All road users',2014)-1)))
print('more cyclists than people in cars:',[y for y in Y if n('Cyclists',y)>n('People in cars',y)])
print('cars 1996-2025 %',round(100*(n('People in cars',2025)/n('People in cars',1996)-1)),'; most cyclists',sorted(((n('Cyclists',y),y) for y in Y),reverse=True)[:3])
print('shares 1996, 2025',[(t,T[t,y]['share_pct']) for t in ('Cyclists','People in cars') for y in (1996,2025)])
A={(r['traveller'],r['age'],int(r['year'])):int(r['deaths']) for r in L('by-age.csv')}
G={'under 20':('Under 15','15-19'),'20-69':('20-29','30-39','40-49','50-59','60-69'),'70 and over':('70-79','80 and over')}
C={g:{y:sum(A['Cyclists',a,y] for a in v) for y in Y} for g,v in G.items()}
for g in C: print('cyclists killed,',g,C[g][1996],C[g][2025],'; a year 1996-2000',sum(C[g][y] for y in range(1996,2001))/5,'2021-2025',sum(C[g][y] for y in range(2021,2026))/5, list(C[g].values()))
q=lambda y0,y1:round(100*sum(C['70 and over'][y] for y in range(y0,y1))/sum(n('Cyclists',y) for y in range(y0,y1))); print('70+ share of cyclists killed: 1996-2000',q(1996,2001),'2021-2025',q(2021,2026),'2025',q(2025,2026))
print('of whom 80+: 1996-2000',sum(A['Cyclists','80 and over',y] for y in range(1996,2001))/5,'2021-2025',sum(A['Cyclists','80 and over',y] for y in range(2021,2026))/5)
m=lambda y0,y1:sum(n('Mobility scooter users',y) for y in range(y0,y1))/5; print('mobility scooter users a year 1996-2000',m(1996,2001),'2021-2025',m(2021,2026),'2025',n('Mobility scooter users',2025))
print('men, women 2024',T['All road users',2024]['men'],T['All road users',2024]['women'],'2025',T['All road users',2025]['men'],T['All road users',2025]['women'])
print('under 15, all road users: 1996',A['All road users','Under 15',1996],'2025',A['All road users','Under 15',2025]); print('vans and lorries 2020-2025',[n('People in vans and lorries',y) for y in range(2020,2026)],'; 2003, 2004 total',n('All road users',2003),n('All road users',2004))
print('2025',[(t,n(t,2025)) for t in sorted({k[0] for k in T},key=lambda t:-n(t,2025))]); print('men cycling 70+ 2024, 2025',[sum(int(r['deaths']) for r in L('detail.csv') if r['traveller']=='Cyclists' and r['sex']=='Men' and r['age'] in G['70 and over'] and r['year']==y) for y in ('2024','2025')])
E
```

Printed on 23 December 2026:

```
All road users [(1996, 1251), (1997, 1235), (1998, 1149), (1999, 1186), (2000, 1166), (2001, 1083), (2002, 1066), (2003, 1088), (2004, 881), (2005, 817), (2006, 811), (2007, 791), (2008, 750), (2009, 720), (2010, 640), (2011, 661), (2012, 650), (2013, 570), (2014, 570), (2015, 621), (2016, 629), (2017, 613), (2018, 678), (2019, 661), (2020, 610), (2021, 582), (2022, 745), (2023, 684), (2024, 675), (2025, 759)]
Cyclists [(1996, 239), (1997, 264), (1998, 212), (1999, 227), (2000, 233), (2001, 225), (2002, 195), (2003, 219), (2004, 180), (2005, 181), (2006, 216), (2007, 189), (2008, 181), (2009, 185), (2010, 162), (2011, 200), (2012, 200), (2013, 184), (2014, 185), (2015, 185), (2016, 189), (2017, 206), (2018, 228), (2019, 203), (2020, 229), (2021, 207), (2022, 290), (2023, 270), (2024, 246), (2025, 281)]
People in cars [(1996, 609), (1997, 591), (1998, 603), (1999, 587), (2000, 543), (2001, 504), (2002, 503), (2003, 496), (2004, 420), (2005, 356), (2006, 340), (2007, 317), (2008, 317), (2009, 296), (2010, 246), (2011, 231), (2012, 232), (2013, 193), (2014, 187), (2015, 224), (2016, 231), (2017, 201), (2018, 233), (2019, 237), (2020, 195), (2021, 175), (2022, 221), (2023, 194), (2024, 220), (2025, 228)]
lowest total [(570, 2013), (570, 2014), (582, 2021)] ; fall 1996-2013 % 54 ; years at or above 2025: [1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2025]
rise since 2014 % 33
more cyclists than people in cars: [2017, 2020, 2021, 2022, 2023, 2024, 2025]
cars 1996-2025 % -63 ; most cyclists [(290, 2022), (281, 2025), (270, 2023)]
shares 1996, 2025 [('Cyclists', '19.1'), ('Cyclists', '37.0'), ('People in cars', '48.7'), ('People in cars', '30.0')]
cyclists killed, under 20 56 19 ; a year 1996-2000 53.8 2021-2025 20.6 [56, 62, 41, 60, 50, 37, 41, 36, 33, 26, 33, 31, 25, 26, 19, 21, 21, 13, 21, 17, 11, 8, 15, 15, 15, 20, 19, 24, 21, 19]
cyclists killed, 20-69 76 101 ; a year 1996-2000 98.4 2021-2025 91.4 [76, 108, 109, 96, 103, 111, 85, 100, 81, 82, 94, 70, 77, 77, 63, 74, 72, 75, 70, 69, 70, 83, 95, 69, 85, 68, 92, 93, 103, 101]
cyclists killed, 70 and over 107 161 ; a year 1996-2000 82.8 2021-2025 146.8 [107, 94, 62, 71, 80, 77, 69, 83, 66, 73, 89, 88, 79, 82, 80, 105, 107, 96, 94, 99, 108, 115, 118, 119, 129, 119, 179, 153, 122, 161]
70+ share of cyclists killed: 1996-2000 35 2021-2025 57 2025 57
of whom 80+: 1996-2000 32.4 2021-2025 75.4
mobility scooter users a year 1996-2000 6.6 2021-2025 47.2 2025 54
men, women 2024 474 201 2025 575 184
under 15, all road users: 1996 68 2025 18
vans and lorries 2020-2025 [23, 14, 27, 16, 6, 40] ; 2003, 2004 total 1088 881
2025 [('All road users', 759), ('Cyclists', 281), ('People in cars', 228), ('Pedestrians', 59), ('Mobility scooter users', 54), ('Motorcyclists', 53), ('People in vans and lorries', 40), ('Moped riders', 38), ('Other', 6), ('Unknown', 0)]
men cycling 70+ 2024, 2025 [78, 118]
```

Not from the data: the e-bike share (at least 41 percent of cyclists killed in 2025) and "has not risen over the past 25 years" are from CBS's release of 9 April 2026, https://www.cbs.nl/en-gb/news/2026/15/more-road-traffic-deaths-in-2025 . Its totals for 2025 (759, 281, 228, 575 men, 184 women, 118 male cyclists aged 70 and over) match this dataset.
