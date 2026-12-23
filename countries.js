/* ====================================================================
   Mapping table for the "Birth country" color mode
   This file must be in the same folder as gedcom-lens.html.
   After editing, simply click "Reload table" in the legend.

   Format (one line per country):
       CountryName = spelling1, spelling2, ...
   - The country name before "=" is displayed in the legend.
   - The spellings after it are matched against the parts of the birth place
     (parts are separated by commas, checked from back to front).
   - Accents, capitalization, periods, and hyphens are ignored
     ("Vallés" = "valles", "Baden-Württemberg" = "baden wurttemberg").
   - A country line may appear multiple times; entries are merged.
   - Lines starting with # are comments.
   [Countries] = country names and abbreviations (usually at the end of the place)
   [Regions]   = federal states, provinces, cities ... (used if no country is given)
   ==================================================================== */
window.COUNTRIES_TEXT = `
[Countries]
Germany = deutschland, germany, alemania, allemagne, germania, duitsland, niemcy, deutsches reich, german empire, deutsches kaiserreich, kaiserreich, preussen, prussia, konigreich preussen, konigreich bayern, konigreich sachsen, konigreich wurttemberg, konigreich hannover, grossherzogtum baden, weimarer republik, ddr, brd, bundesrepublik deutschland, federal republic of germany, west germany, east germany, westdeutschland, ostdeutschland, de, deu, ger
Austria = osterreich, austria, autriche, oostenrijk, osterreich ungarn, austria hungary, osterreichisch ungarische monarchie, kuk, k u k, republik osterreich, at, aut
Switzerland = schweiz, switzerland, suiza, suisse, svizzera, zwitserland, helvetia, swiss, ch, che
Liechtenstein = liechtenstein
Luxembourg = luxemburg, luxembourg, luxemburgo
Belgium = belgien, belgium, belgica, belgique, belgie
Netherlands = niederlande, netherlands, the netherlands, holland, paises bajos, pays bas, olanda, nederland, nl, nld
France = frankreich, france, francia, frankrijk, fr, fra
Italy = italien, italy, italia, italie, ita
Spain = spanien, spain, espana, espagne, spagna, spanje, reino de espana, kingdom of spain, esp
Portugal = portugal
United Kingdom = vereinigtes konigreich, united kingdom, uk, great britain, grossbritannien, reino unido, royaume uni, england, scotland, schottland, wales, northern ireland, nordirland, gb, gbr, britain
Ireland = irland, ireland, irlanda, irlande, eire, republic of ireland
Denmark = danemark, denmark, dinamarca, danmark
Norway = norwegen, norway, noruega, norge
Sweden = schweden, sweden, suecia, sverige
Finland = finnland, finland, finlandia, suomi
Iceland = island, iceland, islandia
Poland = polen, poland, polonia, polska, pologne
Czechia = tschechien, czech republic, czechia, tschechische republik, ceska republika, bohmen, bohemia, mahren, moravia, tschechoslowakei, czechoslovakia, checoslovaquia
Slovakia = slowakei, slovakia, eslovaquia, slovensko
Hungary = ungarn, hungary, hungria, magyarorszag, hongrie
Romania = rumanien, romania, rumania, roumanie
Bulgaria = bulgarien, bulgaria
Greece = griechenland, greece, grecia, grece, hellas
Turkey = turkei, turkey, turkiye, turquia, turquie
Russia = russland, russia, russian federation, rusia, russie, sowjetunion, soviet union, ussr, udssr, urss
Ukraine = ukraine, ucrania
Belarus = weissrussland, belarus, bielorrusia, belorussland
Lithuania = litauen, lithuania, lituania
Latvia = lettland, latvia, letonia
Estonia = estland, estonia
Croatia = kroatien, croatia, croacia, hrvatska
Slovenia = slowenien, slovenia, eslovenia
Serbia = serbien, serbia
Yugoslavia = jugoslawien, yugoslavia
Bosnia and Herzegovina = bosnien und herzegowina, bosnien herzegowina, bosnia and herzegovina, bosnia, bosnien
Montenegro = montenegro
North Macedonia = nordmazedonien, north macedonia, mazedonien, macedonia
Albania = albanien, albania
Moldova = moldau, moldova, moldawien
USA = usa, us, u s a, u s, united states, united states of america, vereinigte staaten, vereinigte staaten von amerika, estados unidos, ee uu, eeuu, etats unis, america, amerika
Canada = kanada, canada
Mexico = mexiko, mexico, mejico, mexique
Argentina = argentinien, argentina, argentine, arg, republica argentina
Brazil = brasilien, brazil, brasil, bresil
Chile = chile
Uruguay = uruguay
Paraguay = paraguay
Bolivia = bolivien, bolivia
Peru = peru
Colombia = kolumbien, colombia
Venezuela = venezuela
Ecuador = ecuador
Cuba = kuba, cuba
Dominican Republic = dominikanische republik, dominican republic, republica dominicana
Puerto Rico = puerto rico
Costa Rica = costa rica
Panama = panama
Guatemala = guatemala
Honduras = honduras
El Salvador = el salvador
Nicaragua = nicaragua
Haiti = haiti
China = china, volksrepublik china, peoples republic of china
Japan = japan, japon
India = indien, india
Israel = israel
Iran = iran
Iraq = irak, iraq
Syria = syrien, syria, siria
Lebanon = libanon, lebanon, libano
Egypt = agypten, egypt, egipto
Morocco = marokko, morocco, marruecos, maroc
Algeria = algerien, algeria, argelia
Tunisia = tunesien, tunisia, tunez
South Africa = sudafrika, south africa
Namibia = namibia, deutsch sudwestafrika, sudwestafrika
Australia = australien, australia
New Zealand = neuseeland, new zealand, nueva zelanda
Philippines = philippinen, philippines, filipinas
Indonesia = indonesien, indonesia
Thailand = thailand
Vietnam = vietnam
South Korea = sudkorea, south korea, korea
Georgia = georgien

[Regions]
Germany = baden wurttemberg, bayern, bavaria, berlin, brandenburg, bremen, hamburg, hessen, hesse, mecklenburg vorpommern, mecklenburg, vorpommern, niedersachsen, lower saxony, nordrhein westfalen, north rhine westphalia, nrw, rheinland pfalz, rhineland palatinate, saarland, sachsen, saxony, sachsen anhalt, schleswig holstein, thuringen, thuringia, rheinland, westfalen, westphalia, franken, schwaben, baden, wurttemberg, pfalz, ostfriesland, ostpreussen, westpreussen, schlesien, silesia, pommern, pomerania, posen, hannover, oldenburg, lippe, anhalt, nassau, kurhessen, holstein, lauenburg, munchen, munich, koln, cologne, frankfurt, stuttgart, dusseldorf, dresden, leipzig, nurnberg, nuremberg, bonn, mannheim, karlsruhe, freiburg, heidelberg, ludwigsburg, ulm, augsburg, kiel, rostock, lubeck
Austria = wien, vienna, tirol, tyrol, salzburg, karnten, carinthia, steiermark, styria, vorarlberg, burgenland, oberosterreich, niederosterreich, upper austria, lower austria, graz, linz, innsbruck, klagenfurt
Switzerland = zurich, bern, basel, luzern, lucerne, genf, geneve, geneva, aargau, st gallen, graubunden, tessin, ticino, wallis, valais, vaud, thurgau, schwyz, uri, zug, glarus, solothurn, schaffhausen, appenzell, neuchatel, neuenburg, lausanne, lugano
USA = alabama, alaska, arizona, arkansas, california, colorado, connecticut, delaware, florida, georgia, hawaii, idaho, illinois, indiana, iowa, kansas, kentucky, louisiana, maine, maryland, massachusetts, michigan, minnesota, mississippi, missouri, montana, nebraska, nevada, new hampshire, new jersey, new mexico, new york, north carolina, north dakota, ohio, oklahoma, oregon, pennsylvania, rhode island, south carolina, south dakota, tennessee, texas, utah, vermont, virginia, washington dc, washington d c, west virginia, wisconsin, wyoming, district of columbia, kalifornien
Spain = andalucia, andalusia, andalusien, cataluna, catalonia, katalonien, catalunya, galicia, galizien, pais vasco, basque country, baskenland, euskadi, castilla y leon, castilla la mancha, castilla, aragon, asturias, asturien, cantabria, navarra, navarre, extremadura, murcia, valencia, comunidad valenciana, baleares, islas baleares, balearen, mallorca, canarias, islas canarias, kanaren, tenerife, las palmas, madrid, barcelona, sevilla, seville, malaga, granada, alicante, almeria, cadiz, huelva, jaen, badajoz, caceres, toledo, ciudad real, cuenca, albacete, zaragoza, huesca, teruel, bilbao, vizcaya, guipuzcoa, alava, san sebastian, pamplona, valladolid, salamanca, burgos, segovia, avila, soria, palencia, zamora, lugo, ourense, pontevedra, a coruna, la coruna, santander, oviedo, gijon, lleida, girona, tarragona, castellon
Argentina = buenos aires, ciudad de buenos aires, capital federal, santa fe, mendoza, tucuman, entre rios, corrientes, misiones, salta, jujuy, chaco, formosa, neuquen, rio negro, chubut, tierra del fuego, la pampa, san luis, catamarca, santiago del estero, rosario, patagonia
Italy = lombardia, lombardei, lombardy, piemonte, piedmont, piemont, veneto, venetien, toscana, tuscany, toskana, lazio, latium, campania, kampanien, sicilia, sicily, sizilien, sardegna, sardinia, sardinien, liguria, ligurien, emilia romagna, puglia, apulia, apulien, calabria, kalabrien, abruzzo, abruzzen, marche, umbria, umbrien, friuli, friaul, trentino, sudtirol, south tyrol, alto adige, trentino alto adige, basilicata, molise, valle d aosta, roma, rome, rom, milano, milan, mailand, napoli, naples, neapel, torino, turin, genova, genoa, genua, venezia, venice, venedig, firenze, florence, florenz, bologna, palermo
France = bretagne, brittany, normandie, normandy, provence, elsass, alsace, lothringen, lorraine, burgund, bourgogne, burgundy, paris, lyon, marseille, bordeaux, toulouse, savoie, savoyen, languedoc, aquitaine, champagne, picardie, auvergne, korsika, corse
United Kingdom = london, manchester, liverpool, birmingham, edinburgh, glasgow, cardiff, belfast, yorkshire, cornwall
Ireland = dublin, cork, galway
Czechia = prag, prague, praha, brunn, brno
Hungary = budapest
Poland = warschau, warsaw, warszawa, krakau, krakow
Russia = moskau, moscow, sankt petersburg, saint petersburg
Mexico = mexiko stadt, mexico city, ciudad de mexico, jalisco, veracruz, puebla, oaxaca, yucatan, chiapas, guanajuato, michoacan, sonora, chihuahua, nuevo leon, monterrey, guadalajara
Brazil = sao paulo, rio de janeiro, minas gerais, bahia, parana, santa catarina, rio grande do sul
Chile = valparaiso
Peru = lima
Colombia = bogota, medellin
Cuba = la habana, havana
Uruguay = montevideo
Canada = ontario, quebec, british columbia, alberta, manitoba, saskatchewan, nova scotia, new brunswick, newfoundland, toronto, montreal, vancouver
Australia = new south wales, queensland, sydney, melbourne
`;
