#!/usr/bin/env python3
"""Generate a realistic, deterministic 10,000-person synthetic GEDCOM file.

Creates a multi-generation, interconnected family tree with historical
migration across countries supported by the standard `countries.js`, plus
a small number of intentional duplicate pairs and plausibility anomalies so
all viewer modes (tree, focus, relationship, country/surname coloring,
statistics, duplicates, plausibility) produce rich results for testing and
README screenshots.

Usage:
    python tests/generate_sample_gedcom.py
    python tests/generate_sample_gedcom.py --count 10000 --out tests/sample_family_tree_10000.ged
"""

from __future__ import annotations

import argparse
import random
from dataclasses import dataclass, field
from pathlib import Path

MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

COUNTRIES: dict[str, dict] = {
    "Germany": {
        "places": ["Berlin, Germany", "Munich, Germany", "Hamburg, Germany", "Cologne, Germany", "Frankfurt, Germany", "Dresden, Germany", "Stuttgart, Germany"],
        "surnames": ["Müller", "Schmidt", "Schneider", "Fischer", "Weber", "Meyer", "Wagner", "Becker", "Schulz", "Hoffmann", "Koch", "Bauer", "Richter", "Klein", "Wolf", "Schröder", "Neumann", "Braun", "Krüger", "Böhm"],
        "m": ["Johann", "Heinrich", "Friedrich", "Wilhelm", "Karl", "August", "Otto", "Hermann", "Ludwig", "Peter", "Georg", "Martin", "Thomas", "Stefan", "Markus", "Lukas", "Felix", "Jonas", "Maximilian", "Paul"],
        "f": ["Anna", "Maria", "Elisabeth", "Katharina", "Margarethe", "Johanna", "Sophie", "Clara", "Helene", "Frieda", "Emma", "Louise", "Greta", "Sabine", "Claudia", "Petra", "Laura", "Hannah", "Lena", "Julia"],
        "emigrate": ["USA", "Canada", "Argentina", "Brazil", "Australia"],
    },
    "Austria": {
        "places": ["Vienna, Austria", "Graz, Austria", "Linz, Austria", "Salzburg, Austria", "Innsbruck, Austria"],
        "surnames": ["Gruber", "Huber", "Bauer", "Wagner", "Pichler", "Steiner", "Moser", "Mayer", "Hofer", "Leitner"],
        "m": ["Josef", "Franz", "Johann", "Anton", "Leopold", "Alois", "Stefan", "Andreas", "Florian", "Jakob"],
        "f": ["Theresia", "Maria", "Josefine", "Klara", "Herta", "Brigitte", "Ingrid", "Monika", "Katharina", "Sophie"],
        "emigrate": ["USA", "Argentina", "Germany"],
    },
    "Switzerland": {
        "places": ["Zurich, Switzerland", "Bern, Switzerland", "Basel, Switzerland", "Geneva, Switzerland", "Lucerne, Switzerland"],
        "surnames": ["Keller", "Weber", "Meier", "Schmid", "Frei", "Gerber", "Brunner", "Baumann", "Zimmermann", "Widmer"],
        "m": ["Hans", "Jakob", "Rudolf", "Werner", "Walter", "Beat", "Reto", "Lukas", "Simon", "Noah"],
        "f": ["Verena", "Heidi", "Rosa", "Margrit", "Barbara", "Regula", "Miriam", "Sandra", "Elena", "Mia"],
        "emigrate": ["USA", "France", "Germany"],
    },
    "Spain": {
        "places": ["Madrid, Spain", "Barcelona, Spain", "Seville, Spain", "Valencia, Spain", "Bilbao, Spain", "Santander, Spain"],
        "surnames": ["García", "Fernández", "González", "Rodríguez", "López", "Martínez", "Sánchez", "Pérez", "Gómez", "Ruiz", "Navarro", "Ortega"],
        "m": ["José", "Antonio", "Manuel", "Francisco", "Juan", "Pedro", "Carlos", "Miguel", "Rafael", "Javier", "Diego", "Mateo"],
        "f": ["María", "Carmen", "Josefa", "Isabel", "Ana", "Dolores", "Pilar", "Teresa", "Lucía", "Sofía", "Elena", "Marta"],
        "emigrate": ["Argentina", "Mexico", "USA", "France"],
    },
    "France": {
        "places": ["Paris, France", "Lyon, France", "Marseille, France", "Bordeaux, France", "Toulouse, France"],
        "surnames": ["Martin", "Bernard", "Dubois", "Thomas", "Robert", "Richard", "Petit", "Durand", "Leroy", "Moreau"],
        "m": ["Jean", "Pierre", "François", "Louis", "Henri", "André", "Michel", "Jacques", "Philippe", "Julien"],
        "f": ["Marie", "Jeanne", "Marguerite", "Louise", "Catherine", "Claire", "Céline", "Camille", "Chloé", "Élise"],
        "emigrate": ["Canada", "USA", "Argentina"],
    },
    "Italy": {
        "places": ["Rome, Italy", "Milan, Italy", "Naples, Italy", "Turin, Italy", "Florence, Italy", "Venice, Italy"],
        "surnames": ["Rossi", "Russo", "Ferrari", "Esposito", "Bianchi", "Romano", "Colombo", "Ricci", "Marino", "Greco"],
        "m": ["Giuseppe", "Giovanni", "Antonio", "Mario", "Luigi", "Francesco", "Angelo", "Marco", "Matteo", "Luca"],
        "f": ["Maria", "Anna", "Giuseppina", "Rosa", "Angela", "Giovanna", "Teresa", "Lucia", "Giulia", "Chiara"],
        "emigrate": ["Argentina", "USA", "Brazil", "Australia"],
    },
    "Netherlands": {
        "places": ["Amsterdam, Netherlands", "Rotterdam, Netherlands", "Utrecht, Netherlands", "The Hague, Netherlands"],
        "surnames": ["de Jong", "Jansen", "de Vries", "van den Berg", "Bakker", "Visser", "Smit", "Meijer", "de Boer", "Mulder"],
        "m": ["Jan", "Willem", "Hendrik", "Cornelis", "Pieter", "Gerrit", "Bram", "Daan", "Sem", "Thijs"],
        "f": ["Johanna", "Cornelia", "Hendrika", "Gerritje", "Anouk", "Lotte", "Sanne", "Fleur", "Eva", "Iris"],
        "emigrate": ["USA", "Canada", "Australia"],
    },
    "Poland": {
        "places": ["Warsaw, Poland", "Krakow, Poland", "Gdansk, Poland", "Wroclaw, Poland", "Poznan, Poland"],
        "surnames": ["Nowak", "Kowalski", "Wiśniewski", "Wójcik", "Kowalczyk", "Kamiński", "Lewandowski", "Zieliński", "Szymański", "Woźniak"],
        "m": ["Jan", "Stanisław", "Józef", "Andrzej", "Piotr", "Krzysztof", "Marek", "Tomasz", "Paweł", "Jakub"],
        "f": ["Anna", "Maria", "Katarzyna", "Zofia", "Jadwiga", "Helena", "Agnieszka", "Magdalena", "Julia", "Zuzanna"],
        "emigrate": ["USA", "Germany", "Canada", "Australia"],
    },
    "Czechia": {
        "places": ["Prague, Czechia", "Brno, Czechia", "Ostrava, Czechia", "Plzen, Czechia"],
        "surnames": ["Novák", "Svoboda", "Novotný", "Dvořák", "Černý", "Procházka", "Kučera", "Veselý", "Horák", "Němec"],
        "m": ["Jan", "František", "Josef", "Václav", "Karel", "Jaroslav", "Petr", "Tomáš", "Martin", "Lukáš"],
        "f": ["Marie", "Anna", "Božena", "Ludmila", "Věra", "Jana", "Eva", "Petra", "Tereza", "Eliška"],
        "emigrate": ["Austria", "Germany", "USA"],
    },
    "United Kingdom": {
        "places": ["London, United Kingdom", "Manchester, United Kingdom", "Liverpool, United Kingdom", "Edinburgh, United Kingdom", "Birmingham, United Kingdom"],
        "surnames": ["Smith", "Jones", "Taylor", "Brown", "Williams", "Wilson", "Johnson", "Davies", "Robinson", "Wright"],
        "m": ["John", "William", "Thomas", "George", "James", "Henry", "Edward", "Arthur", "Oliver", "Harry"],
        "f": ["Mary", "Elizabeth", "Sarah", "Margaret", "Emily", "Alice", "Florence", "Charlotte", "Amelia", "Olivia"],
        "emigrate": ["USA", "Canada", "Australia"],
    },
    "Ireland": {
        "places": ["Dublin, Ireland", "Cork, Ireland", "Galway, Ireland", "Limerick, Ireland"],
        "surnames": ["Murphy", "Kelly", "O'Sullivan", "Walsh", "O'Brien", "Byrne", "Ryan", "O'Connor", "O'Neill", "Doyle"],
        "m": ["Patrick", "Michael", "John", "Thomas", "James", "Daniel", "Sean", "Liam", "Connor", "Eoin"],
        "f": ["Bridget", "Mary", "Margaret", "Catherine", "Ellen", "Nora", "Aoife", "Siobhán", "Ciara", "Niamh"],
        "emigrate": ["USA", "United Kingdom", "Australia", "Canada"],
    },
    "Sweden": {
        "places": ["Stockholm, Sweden", "Gothenburg, Sweden", "Malmö, Sweden", "Uppsala, Sweden"],
        "surnames": ["Andersson", "Johansson", "Karlsson", "Nilsson", "Eriksson", "Larsson", "Olsson", "Persson", "Svensson", "Gustafsson"],
        "m": ["Erik", "Lars", "Karl", "Anders", "Johan", "Per", "Nils", "Oskar", "Axel", "Filip"],
        "f": ["Anna", "Karin", "Kristina", "Ingrid", "Astrid", "Maja", "Elsa", "Freja", "Linnea", "Klara"],
        "emigrate": ["USA", "Canada", "Germany"],
    },
    "Norway": {
        "places": ["Oslo, Norway", "Bergen, Norway", "Trondheim, Norway", "Stavanger, Norway"],
        "surnames": ["Hansen", "Johansen", "Olsen", "Larsen", "Andersen", "Pedersen", "Nilsen", "Kristiansen", "Jensen", "Sørensen"],
        "m": ["Ole", "Hans", "Lars", "Arne", "Tor", "Bjørn", "Henrik", "Magnus", "Jonas", "Emil"],
        "f": ["Ingrid", "Sigrid", "Astrid", "Solveig", "Liv", "Kari", "Nora", "Emma", "Sofie", "Maja"],
        "emigrate": ["USA", "Canada"],
    },
    "USA": {
        "places": ["New York, USA", "Chicago, USA", "Boston, USA", "Philadelphia, USA", "Milwaukee, USA", "St. Louis, USA", "San Francisco, USA", "Minneapolis, USA"],
        "surnames": ["Miller", "Anderson", "Johnson", "Smith", "Brown", "Wilson", "Davis", "Clark", "Lewis", "Walker"],
        "m": ["John", "William", "James", "Charles", "George", "Robert", "Edward", "Michael", "Daniel", "Benjamin"],
        "f": ["Mary", "Anna", "Helen", "Margaret", "Ruth", "Dorothy", "Sarah", "Emily", "Grace", "Chloe"],
        "emigrate": ["Canada", "United Kingdom", "Germany"],
    },
    "Canada": {
        "places": ["Toronto, Canada", "Montreal, Canada", "Vancouver, Canada", "Halifax, Canada", "Winnipeg, Canada"],
        "surnames": ["Tremblay", "Roy", "Gagnon", "Campbell", "Stewart", "MacDonald", "Reid", "Scott", "Young", "Ross"],
        "m": ["William", "James", "Robert", "Joseph", "Jean", "David", "Liam", "Noah", "Lucas", "Ethan"],
        "f": ["Mary", "Margaret", "Marie", "Sarah", "Catherine", "Emma", "Olivia", "Sophie", "Charlotte", "Amelia"],
        "emigrate": ["USA"],
    },
    "Argentina": {
        "places": ["Buenos Aires, Argentina", "Córdoba, Argentina", "Rosario, Argentina", "Mendoza, Argentina", "La Plata, Argentina"],
        "surnames": ["González", "Rodríguez", "Gómez", "Fernández", "López", "Martínez", "Díaz", "Pérez", "Rossi", "Romero"],
        "m": ["Juan", "Carlos", "José", "Luis", "Jorge", "Héctor", "Martín", "Santiago", "Mateo", "Valentín"],
        "f": ["María", "Rosa", "Beatriz", "Susana", "Graciela", "Laura", "Sofía", "Valentina", "Camila", "Lucía"],
        "emigrate": ["Spain", "Italy", "USA"],
    },
    "Brazil": {
        "places": ["São Paulo, Brazil", "Rio de Janeiro, Brazil", "Porto Alegre, Brazil", "Curitiba, Brazil"],
        "surnames": ["Silva", "Santos", "Oliveira", "Souza", "Rodrigues", "Ferreira", "Alves", "Pereira", "Lima", "Costa"],
        "m": ["José", "Antônio", "João", "Francisco", "Carlos", "Paulo", "Pedro", "Lucas", "Gabriel", "Rafael"],
        "f": ["Maria", "Ana", "Francisca", "Antônia", "Juliana", "Fernanda", "Beatriz", "Laura", "Helena", "Alice"],
        "emigrate": ["Argentina", "USA"],
    },
    "Mexico": {
        "places": ["Mexico City, Mexico", "Guadalajara, Mexico", "Monterrey, Mexico", "Puebla, Mexico"],
        "surnames": ["Hernández", "García", "Martínez", "López", "González", "Pérez", "Rodríguez", "Sánchez", "Ramírez", "Cruz"],
        "m": ["José", "Juan", "Miguel", "Carlos", "Luis", "Alejandro", "Javier", "Diego", "Mateo", "Sebastián"],
        "f": ["María", "Guadalupe", "Juana", "Rosa", "Sofía", "Valentina", "Camila", "Isabella", "Lucía", "Elena"],
        "emigrate": ["USA", "Spain"],
    },
    "Australia": {
        "places": ["Sydney, Australia", "Melbourne, Australia", "Brisbane, Australia", "Adelaide, Australia"],
        "surnames": ["Smith", "Jones", "Williams", "Brown", "Wilson", "Taylor", "Johnson", "White", "Martin", "Anderson"],
        "m": ["John", "William", "Arthur", "Jack", "George", "Thomas", "Oliver", "Noah", "Lachlan", "Liam"],
        "f": ["Mary", "Margaret", "Kathleen", "Helen", "Patricia", "Charlotte", "Amelia", "Olivia", "Isla", "Mia"],
        "emigrate": ["United Kingdom", "USA"],
    },
}

OCCUPATIONS_EARLY = [
    "Farmer", "Blacksmith", "Carpenter", "Baker", "Tailor", "Shoemaker",
    "Miller", "Weaver", "Butcher", "Cooper", "Mason", "Merchant",
    "Innkeeper", "Teacher", "Clerk", "Seamstress", "Midwife",
]
OCCUPATIONS_MODERN = [
    "Engineer", "Teacher", "Nurse", "Physician", "Accountant", "Architect",
    "Software Developer", "Electrician", "Pharmacist", "Lawyer", "Journalist",
    "Graphic Designer", "Mechanic", "Chef", "Librarian", "Scientist",
]

FOUNDER_COUNTRIES = [
    ("Germany", "Müller"),
    ("Spain", "García"),
    ("Italy", "Rossi"),
    ("United Kingdom", "Smith"),
    ("France", "Martin"),
    ("Poland", "Nowak"),
    ("Sweden", "Andersson"),
    ("Ireland", "Murphy"),
]

SOURCES = [
    ("S1", "Church Parish Register", "Parish Archives"),
    ("S2", "Civil Registration Records", "Municipal Registry Office"),
    ("S3", "National Census Collection", "National Archives"),
    ("S4", "Passenger & Immigration Lists", "Port Authority Records"),
]


@dataclass
class Person:
    id: int
    given: str
    surname: str
    sex: str
    country: str
    by: int
    bdate: str
    bplace: str
    dy: int | None
    ddate: str | None
    dplace: str | None
    gen: int
    occu: str | None = None
    note: str | None = None
    sour: str | None = None
    famc: int | None = None
    fams: list[int] = field(default_factory=list)


@dataclass
class Family:
    id: int
    husb: int
    wife: int
    kids: list[int] = field(default_factory=list)
    mdate: str | None = None
    mplace: str | None = None
    div: bool = False


def fmt_date(rng: random.Random, year: int, approx_prob: float = 0.14) -> str:
    r = rng.random()
    if r < approx_prob:
        return f"ABT {year}"
    if r < approx_prob + 0.05:
        return f"{year}"
    month = rng.randint(1, 12)
    day = rng.randint(1, 28)
    return f"{day} {MONTHS[month - 1]} {year}"


def pick_death(rng: random.Random, by: int, max_year: int = 2026) -> tuple[int | None, str | None]:
    age_roll = rng.random()
    if by < 1915:
        if age_roll < 0.08:
            lifespan = rng.randint(0, 12)
        elif age_roll < 0.98:
            lifespan = rng.randint(35, 86)
        else:
            lifespan = rng.randint(95, 103)
    elif by < 1955:
        if age_roll < 0.03:
            lifespan = rng.randint(1, 18)
        elif age_roll < 0.97:
            lifespan = rng.randint(52, 92)
        else:
            lifespan = rng.randint(95, 104)
    else:
        lifespan = rng.randint(68, 96) if rng.random() < 0.85 else rng.randint(25, 67)

    dy = by + lifespan
    if dy > max_year:
        return None, None
    return dy, fmt_date(rng, dy, approx_prob=0.10)


def generate_gedcom(target_count: int = 10000, seed: int = 42, max_year: int = 2026) -> tuple[str, dict]:
    rng = random.Random(seed)
    people: list[Person] = []
    families: list[Family] = []
    by_gen: list[list[Person]] = [[] for _ in range(11)]

    def make_person(
        sex: str,
        country: str,
        by: int,
        gen: int,
        surname: str | None = None,
        given: str | None = None,
        famc: int | None = None,
        skip_death: bool = False,
        force_dy: int | None = None,
    ) -> Person:
        cdata = COUNTRIES[country]
        if given is None:
            given = rng.choice(cdata["m"] if sex == "M" else cdata["f"])
        if surname is None:
            surname = rng.choice(cdata["surnames"])
        place = rng.choice(cdata["places"])
        bdate = fmt_date(rng, by, approx_prob=0.18 if by < 1850 else 0.08)
        if skip_death:
            dy, ddate, dplace = None, None, None
        elif force_dy is not None:
            dy = force_dy
            ddate = fmt_date(rng, dy, approx_prob=0.05)
            dplace = place
        else:
            dy, ddate = pick_death(rng, by, max_year=max_year)
            dplace = place if dy is not None else None

        occu = None
        if (dy is None and max_year - by >= 22) or (dy is not None and dy - by >= 22):
            if rng.random() < 0.42:
                occu = rng.choice(OCCUPATIONS_EARLY if by < 1920 else OCCUPATIONS_MODERN)

        note = None
        if rng.random() < 0.04:
            note = f"Synthetic test record (generation {gen + 1}, {country} branch)."

        sour = rng.choice(SOURCES)[0] if rng.random() < 0.35 else None

        p = Person(
            id=len(people) + 1,
            given=given,
            surname=surname,
            sex=sex,
            country=country,
            by=by,
            bdate=bdate,
            bplace=place,
            dy=dy,
            ddate=ddate,
            dplace=dplace,
            gen=gen,
            occu=occu,
            note=note,
            sour=sour,
            famc=famc,
        )
        people.append(p)
        if gen < len(by_gen):
            by_gen[gen].append(p)
        return p

    def make_family(husb: Person, wife: Person, m_year: int) -> Family:
        mplace = wife.bplace if rng.random() < 0.45 else husb.bplace
        mdate = fmt_date(rng, m_year, approx_prob=0.12 if m_year < 1850 else 0.05) if m_year <= max_year else None
        div = bool(m_year >= 1950 and rng.random() < 0.07)
        fam = Family(id=len(families) + 1, husb=husb.id, wife=wife.id, mdate=mdate, mplace=mplace, div=div)
        families.append(fam)
        husb.fams.append(fam.id)
        wife.fams.append(fam.id)
        return fam

    def maybe_migrate(country: str, birth_year: int) -> str:
        cdata = COUNTRIES[country]
        if birth_year >= 1845 and birth_year <= 1985 and rng.random() < 0.16:
            return rng.choice(cdata["emigrate"])
        if birth_year > 1985 and rng.random() < 0.08:
            return rng.choice(list(COUNTRIES.keys()))
        return country

    # Seed founding couples (generation 0)
    queue: list[tuple[Family, int, int]] = []  # (family, generation_of_parents, base_marriage_year)
    for country, surname in FOUNDER_COUNTRIES:
        if len(people) + 2 > target_count:
            break
        by_h = rng.randint(1725, 1742)
        by_w = by_h + rng.randint(-2, 5)
        h = make_person("M", country, by_h, gen=0, surname=surname)
        w = make_person("F", country, by_w, gen=0)
        fam = make_family(h, w, m_year=max(by_h, by_w) + rng.randint(20, 26))
        queue.append((fam, 0, max(by_h, by_w) + 24))

    # Breadth-first expansion across generations, reserving space for seeded duplicates/anomalies
    reserve = 12 if target_count >= 500 else 0
    main_limit = target_count - reserve
    q_idx = 0
    while len(people) < main_limit and q_idx < len(queue):
        fam, pgen, myear = queue[q_idx]
        q_idx += 1
        cgen = pgen + 1
        if cgen > 9:
            continue

        father = people[fam.husb - 1]
        mother = people[fam.wife - 1]

        # Decide number of children (higher in earlier generations, tapering off near target)
        remaining = main_limit - len(people)
        if cgen <= 2:
            n_kids = rng.randint(3, 5)
        elif cgen <= 4:
            n_kids = rng.randint(2, 4)
        elif cgen <= 6:
            n_kids = rng.randint(2, 3)
        else:
            n_kids = rng.randint(1, 3)
        n_kids = min(n_kids, remaining)

        for k_i in range(n_kids):
            if len(people) >= main_limit:
                break
            c_by = myear + 1 + k_i * 2 + rng.randint(0, 1)
            if c_by > max_year:
                continue
            sex = "M" if rng.random() < 0.5 else "F"
            child_country = maybe_migrate(father.country, c_by)
            child = make_person(
                sex=sex,
                country=child_country,
                by=c_by,
                gen=cgen,
                surname=father.surname if rng.random() < 0.92 else mother.surname,
                famc=fam.id,
            )
            fam.kids.append(child.id)

            # Decide if child marries & starts next generation (~72% marry, some stay unmarried)
            marry_prob = 0.85 if cgen <= 2 else 0.70
            marry_year = c_by + rng.randint(21, 29)
            if cgen < 9 and marry_year <= max_year and len(people) < main_limit and rng.random() < marry_prob:
                # 18% chance of marrying someone from another branch in the same generation (creates pedigree collapse)
                spouse: Person | None = None
                if cgen >= 2 and rng.random() < 0.18:
                    candidates = [
                        c for c in by_gen[cgen]
                        if c.id != child.id
                        and c.sex != child.sex
                        and c.famc != child.famc
                        and not c.fams
                        and abs(c.by - child.by) <= 10
                    ]
                    if candidates:
                        spouse = rng.choice(candidates)

                if spouse is None and len(people) < main_limit:
                    sp_sex = "F" if sex == "M" else "M"
                    sp_country = child_country if rng.random() < 0.78 else rng.choice(list(COUNTRIES.keys()))
                    sp_by = c_by + rng.randint(-4, 4)
                    if sp_by > max_year - 18:
                        continue
                    spouse = make_person(sp_sex, sp_country, sp_by, gen=cgen)

                if spouse is not None:
                    husb, wife = (child, spouse) if child.sex == "M" else (spouse, child)
                    nfam = make_family(husb, wife, marry_year)
                    queue.append((nfam, cgen, marry_year))

    # Reserve a few intentional duplicate records & plausibility anomalies before topping up
    dup_added = 0
    if len(people) >= 400 and len(people) + 12 <= target_count:
        sample_candidates = [p for p in people[50:800] if p.dy is not None and p.by < 1950]
        rng.shuffle(sample_candidates)
        for src in sample_candidates[:6]:
            if len(people) >= target_count:
                break
            dup_given = src.given
            dup_by = src.by
            if dup_added % 2 == 1:
                # Slight spelling variant for fuzzy duplicate detection
                dup_given = src.given[:-1] if len(src.given) > 4 else src.given + "a"
                dup_by = src.by + 1
            make_person(
                sex=src.sex,
                country=src.country,
                by=dup_by,
                gen=src.gen,
                surname=src.surname,
                given=dup_given,
                force_dy=src.dy,
            )
            dup_added += 1

    # Add a few harmless plausibility check examples (e.g., 1820s birth with no death date)
    anom_added = 0
    for country in ("Germany", "Spain", "USA"):
        if len(people) >= target_count:
            break
        make_person("M", country, rng.randint(1820, 1840), gen=2, skip_death=True)
        anom_added += 1

    # Top up cleanly until reaching exact target_count by attaching remaining children to existing families
    top_idx = 0
    while len(people) < target_count:
        fam = families[top_idx % len(families)]
        top_idx += 1
        father = people[fam.husb - 1]
        base_by = min(max_year, max(father.by + 24, max((people[k - 1].by for k in fam.kids), default=father.by + 24) + 2))
        if base_by > max_year:
            base_by = max_year
        child = make_person(
            sex="M" if rng.random() < 0.5 else "F",
            country=father.country,
            by=base_by,
            gen=min(9, father.gen + 1),
            surname=father.surname,
            famc=fam.id,
        )
        fam.kids.append(child.id)

    # Serialize to GEDCOM 5.5.1 UTF-8
    lines = [
        "0 HEAD",
        "1 SOUR GedcomViewerSampleGen",
        "2 VERS 1.0",
        "2 NAME GEDCOM Lens Synthetic Test Generator",
        "1 GEDC",
        "2 VERS 5.5.1",
        "2 FORM LINEAGE-LINKED",
        "1 CHAR UTF-8",
        f"1 NOTE Synthetic family tree with {len(people)} individuals for testing and screenshots. No real personal data.",
    ]

    for sid, title, auth in SOURCES:
        lines.extend([f"0 @{sid}@ SOUR", f"1 TITL {title}", f"1 AUTH {auth}"])

    for p in people:
        lines.append(f"0 @I{p.id}@ INDI")
        lines.append(f"1 NAME {p.given} /{p.surname}/")
        lines.append(f"2 GIVN {p.given}")
        lines.append(f"2 SURN {p.surname}")
        lines.append(f"1 SEX {p.sex}")
        lines.append("1 BIRT")
        lines.append(f"2 DATE {p.bdate}")
        lines.append(f"2 PLAC {p.bplace}")
        if p.ddate:
            lines.append("1 DEAT")
            lines.append(f"2 DATE {p.ddate}")
            if p.dplace:
                lines.append(f"2 PLAC {p.dplace}")
        if p.occu:
            lines.append(f"1 OCCU {p.occu}")
        if p.note:
            lines.append(f"1 NOTE {p.note}")
        if p.sour:
            lines.append(f"1 SOUR @{p.sour}@")
        if p.famc is not None:
            lines.append(f"1 FAMC @F{p.famc}@")
        for fid in p.fams:
            lines.append(f"1 FAMS @F{fid}@")

    for f in families:
        lines.append(f"0 @F{f.id}@ FAM")
        lines.append(f"1 HUSB @I{f.husb}@")
        lines.append(f"1 WIFE @I{f.wife}@")
        if f.mdate:
            lines.append("1 MARR")
            lines.append(f"2 DATE {f.mdate}")
            if f.mplace:
                lines.append(f"2 PLAC {f.mplace}")
        if f.div:
            lines.append("1 DIV Y")
        for kid in f.kids:
            lines.append(f"1 CHIL @I{kid}@")

    lines.append("0 TRLR")
    ged_text = "\n".join(lines) + "\n"

    countries_used = sorted({p.country for p in people})
    stats = {
        "people": len(people),
        "families": len(families),
        "countries": len(countries_used),
        "generations": max(p.gen for p in people) + 1,
        "duplicates_seeded": dup_added,
        "anomalies_seeded": anom_added,
    }
    return ged_text, stats


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a synthetic GEDCOM file for testing and screenshots.")
    parser.add_argument("--count", type=int, default=10000, help="Target number of individuals (default: 10000)")
    parser.add_argument("--seed", type=int, default=42, help="Random seed for reproducible output (default: 42)")
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).with_name("sample_family_tree_10000.ged"),
        help="Output .ged path (default: tests/sample_family_tree_10000.ged)",
    )
    args = parser.parse_args()

    ged_text, stats = generate_gedcom(target_count=args.count, seed=args.seed)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(ged_text, encoding="utf-8")
    size_mb = args.out.stat().st_size / (1024 * 1024)
    print(f"Generated {args.out} ({size_mb:.2f} MB)")
    print(
        f"  People: {stats['people']}, Families: {stats['families']}, "
        f"Countries: {stats['countries']}, Generations: {stats['generations']}, "
        f"Seeded duplicates: {stats['duplicates_seeded']}, Seeded anomalies: {stats['anomalies_seeded']}"
    )


if __name__ == "__main__":
    main()
