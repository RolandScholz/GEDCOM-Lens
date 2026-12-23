// Zero-dependency unit tests for gedcom-lens.html core logic.
// Run with Node.js (v18+): node --test tests/test_viewer_logic.mjs

import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import test from "node:test";
import vm from "node:vm";
import { fileURLToPath } from "node:url";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const html = fs.readFileSync(path.join(ROOT, "gedcom-lens.html"), "utf8");

const startMarker = "// ==LOGIC-START==";
const endMarker = "// ==LOGIC-END==";
const startIdx = html.indexOf(startMarker);
const endIdx = html.indexOf(endMarker);
assert.ok(startIdx >= 0 && endIdx > startIdx, "LOGIC markers must exist in gedcom-lens.html");

const logicCode = html.slice(startIdx, endIdx);
const sandbox = {
  console,
  TextDecoder,
  tr: (key, vars) => (vars ? `${key}:${JSON.stringify(vars)}` : key),
};
vm.createContext(sandbox);
vm.runInContext(logicCode, sandbox, { filename: "gedcom-lens-logic.js" });

const {
  buildCountryMaps,
  resolveCountry,
  assignCountries,
  parseGedcom,
  extractData,
  parseName,
  yearOf,
  parseMonthDay,
  fixMojibake,
  computeLayout,
  findRelation,
  relPhrase,
  jaroWinkler,
  findDuplicateClusters,
} = sandbox;

test("buildCountryMaps merges base and custom texts without leaking section headers", () => {
  const base = `
[Countries]
Germany = deutschland, germany
Spain = spanien, spain
[Regions]
Germany = bayern
`;
  const custom = `
# No section header at top should be ignored, not appended to base [Regions]
Orphan = shouldnotappear
[Countries]
Germany = deutsches reich
[Regions]
Germany = paderborn
Spain = laredo
`;
  const info = buildCountryMaps(base, custom);
  assert.equal(info.countries, 2); // Germany is not double-counted
  assert.equal(resolveCountry("Paderborn"), "Germany");
  assert.equal(resolveCountry("Laredo, España"), "Spain");
  assert.equal(resolveCountry("München, Deutsches Reich"), "Germany");
  assert.equal(resolveCountry("shouldnotappear"), null);
});

test("resolveCountry respects normalization and aliases", () => {
  buildCountryMaps(`
[Countries]
Germany = deutschland, preussen
[Regions]
Germany = baden wurttemberg
`);
  assert.equal(resolveCountry("Stuttgart, Baden-Württemberg"), "Germany");
  assert.equal(resolveCountry("Preußen"), "Germany");
  assert.equal(resolveCountry("Unknown City", { "unknown city": "CustomLand" }), "CustomLand");
});

test("assignCountries counts matched, unmatched, and missing places", () => {
  buildCountryMaps("[Countries]\nGermany = germany\n");
  const people = [
    { bplace: "Berlin, Germany" },
    { bplace: "Mysteryville" },
    { bplace: "" },
  ];
  const res = assignCountries(people, {});
  assert.equal(people[0].cc, "Germany");
  assert.equal(people[1].cc, "?");
  assert.equal(people[2].cc, "-");
  assert.equal(res.unmatchedCount, 1);
  assert.equal(res.noPlace, 1);
});

test("parseGedcom and extractData parse families, names, and dates", () => {
  const ged = `
0 @I1@ INDI
1 NAME Johann /Müller/
1 SEX M
1 BIRT
2 DATE ABT 12 MRZ 1880
2 PLAC Berlin, Germany
1 FAMS @F1@
0 @I2@ INDI
1 NAME Anna /Schmidt/
1 SEX F
1 BIRT
2 DATE 1882
1 FAMS @F1@
0 @I3@ INDI
1 NAME Karl /Müller/
1 SEX M
1 BIRT
2 DATE 1905
1 FAMC @F1@
0 @F1@ FAM
1 HUSB @I1@
1 WIFE @I2@
1 CHIL @I3@
`;
  const { people, fams } = extractData(parseGedcom(ged));
  assert.equal(people.length, 3);
  assert.equal(fams.length, 1);
  assert.deepEqual({ ...parseName("Johann /Müller/ Jr.") }, { given: "Johann Jr.", surname: "Müller" });
  assert.equal(yearOf("ABT 12 MRZ 1880"), 1880);
  assert.deepEqual({ ...parseMonthDay("12 MRZ 1880") }, { day: 12, month: 3, year: 1880 });
  assert.equal(people[2].famc[0], fams[0]);
});

test("findRelation detects parent, sibling, half-sibling, and spouse", () => {
  const ged = `
0 @I1@ INDI
1 NAME Father /One/
1 SEX M
1 FAMS @F1@
1 FAMS @F2@
0 @I2@ INDI
1 NAME Mother /One/
1 SEX F
1 FAMS @F1@
0 @I3@ INDI
1 NAME Child /A/
1 SEX M
1 FAMC @F1@
0 @I4@ INDI
1 NAME Child /B/
1 SEX F
1 FAMC @F1@
0 @I5@ INDI
1 NAME Mother /Two/
1 SEX F
1 FAMS @F2@
0 @I6@ INDI
1 NAME Half /C/
1 SEX M
1 FAMC @F2@
0 @F1@ FAM
1 HUSB @I1@
1 WIFE @I2@
1 CHIL @I3@
1 CHIL @I4@
0 @F2@ FAM
1 HUSB @I1@
1 WIFE @I5@
1 CHIL @I6@
`;
  const { people } = extractData(parseGedcom(ged));
  const byId = new Map(people.map((p) => [p.id, p]));

  const sp = findRelation(byId.get("@I1@"), byId.get("@I2@"));
  assert.ok(sp.spouseFam);

  const pc = findRelation(byId.get("@I1@"), byId.get("@I3@"));
  assert.equal(pc.groups[0].dA, 0);
  assert.equal(pc.groups[0].dB, 1);
  assert.equal(relPhrase(1, 0, "M", false), "der Sohn");
  assert.equal(relPhrase(0, 3, "M", false), "der Urgroßvater");
  assert.equal(relPhrase(3, 0, "F", false), "die Urenkelin");

  const sib = findRelation(byId.get("@I3@"), byId.get("@I4@"));
  assert.equal(sib.groups[0].dA, 1);
  assert.equal(sib.groups[0].dB, 1);
  assert.equal(relPhrase(1, 1, "F", false), "die Schwester");
  assert.equal(relPhrase(1, 1, "M", true), "der Halbbruder");
  assert.equal(relPhrase(1, 3, "M", false), "der Großonkel");
  assert.equal(relPhrase(1, 4, "M", false), "der Urgroßonkel");
  assert.equal(relPhrase(2, 2, "M", false), "der Cousin 1. Grades");
});

test("duplicate detection finds exact duplicates and scores similar names high", () => {
  assert.ok(jaroWinkler("Johann", "Johan") > 0.9);
  const ged = `
0 @I1@ INDI
1 NAME Anna /Weber/
1 SEX F
1 BIRT
2 DATE 1900
0 @I2@ INDI
1 NAME Anna /Weber/
1 SEX F
1 BIRT
2 DATE 1900
0 @I3@ INDI
1 NAME Otto /Weber/
1 SEX M
1 BIRT
2 DATE 1920
`;
  const { people } = extractData(parseGedcom(ged));
  const clusters = findDuplicateClusters(people, { mode: "exact" });
  assert.equal(clusters.length, 1);
  assert.equal(clusters[0].allExact, true);
  assert.equal(clusters[0].members.length, 2);
});

test("fixMojibake repairs common UTF-8-as-Latin1 umlauts", () => {
  assert.equal(fixMojibake("MÃ¼ller"), "Müller");
});

const sampleGedPath = path.join(ROOT, "tests", "sample_family_tree_10000.ged");
test("smoke test: 10,000-person sample GEDCOM parses, matches countries, and lays out cleanly", { skip: !fs.existsSync(sampleGedPath) }, () => {
  const countriesSrc = fs.readFileSync(path.join(ROOT, "countries.js"), "utf8");
  const countryBox = { window: {} };
  vm.createContext(countryBox);
  vm.runInContext(countriesSrc, countryBox);

  const ged = fs.readFileSync(sampleGedPath, "utf8");
  const { people, fams } = extractData(parseGedcom(ged));
  assert.equal(people.length, 10000);
  assert.ok(fams.length > 0);

  const tableInfo = buildCountryMaps(countryBox.window.COUNTRIES_TEXT || "");
  assert.ok(tableInfo.countries >= 80);

  const cinfo = assignCountries(people, {});
  assert.equal(cinfo.stats.length, 19);
  assert.equal(cinfo.unmatchedCount, 0);
  assert.equal(cinfo.noPlace, 0);

  computeLayout(people, fams);
  const badCoords = people.filter((p) => !Number.isFinite(p.x) || !Number.isFinite(p.y)).length;
  assert.equal(badCoords, 0);

  const exactDups = findDuplicateClusters(people, { mode: "exact" });
  assert.ok(exactDups.length >= 1, "expected seeded exact duplicate clusters");
});
