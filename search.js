"use strict";

/* ------------------------------------------------------------------ *
 *  GEDCOM Lens — Advanced Person Search (DOM-free logic module)      *
 * ------------------------------------------------------------------ */

(function (global) {
  const S_MONTHS = {
    JAN: 1, FEB: 2, MAR: 3, MRZ: 3, APR: 4, MAY: 5, MAI: 5, JUN: 6,
    JUL: 7, AUG: 8, SEP: 9, OCT: 10, OKT: 10, NOV: 11, DEC: 12, DEZ: 12
  };

  function daysInMonth(y, m) {
    return new Date(y, m, 0).getDate();
  }

  function dayNum(y, m, d) {
    return y * 10000 + m * 100 + d;
  }

  function fmtDayNum(n) {
    if (n === null || n === undefined) return '';
    const y = Math.floor(n / 10000);
    const m = Math.floor((n % 10000) / 100);
    const d = n % 100;
    const p2 = x => String(x).padStart(2, '0');
    return p2(d) + '.' + p2(m) + '.' + y;
  }

  function parseSingleDatePart(raw) {
    if (!raw) return null;
    const s = String(raw).toUpperCase().replace(/[,;]/g, ' ').replace(/\s+/g, ' ').trim();
    if (!s) return null;

    // DD.MM.YYYY or D.M.YYYY
    let m = /^(\d{1,2})\.(\d{1,2})\.(\d{3,4})$/.exec(s);
    if (m) {
      const d = +m[1], mo = +m[2], y = +m[3];
      if (mo >= 1 && mo <= 12 && d >= 1 && d <= daysInMonth(y, mo)) {
        return { lo: dayNum(y, mo, d), hi: dayNum(y, mo, d), exact: true, y, m: mo, d };
      }
    }

    // YYYY-MM-DD
    m = /^(\d{3,4})-(\d{1,2})-(\d{1,2})$/.exec(s);
    if (m) {
      const y = +m[1], mo = +m[2], d = +m[3];
      if (mo >= 1 && mo <= 12 && d >= 1 && d <= daysInMonth(y, mo)) {
        return { lo: dayNum(y, mo, d), hi: dayNum(y, mo, d), exact: true, y, m: mo, d };
      }
    }

    // DD MON YYYY (e.g. 12 MAR 1850, 12. MRZ 1850)
    m = /^(\d{1,2})\.?\s+([A-ZÄÖÜ]{3,})\.?\s+(\d{3,4})$/.exec(s);
    if (m && S_MONTHS[m[2].slice(0, 3)]) {
      const d = +m[1], mo = S_MONTHS[m[2].slice(0, 3)], y = +m[3];
      if (d >= 1 && d <= daysInMonth(y, mo)) {
        return { lo: dayNum(y, mo, d), hi: dayNum(y, mo, d), exact: true, y, m: mo, d };
      }
    }

    // MON YYYY
    m = /^([A-ZÄÖÜ]{3,})\.?\s+(\d{3,4})$/.exec(s);
    if (m && S_MONTHS[m[1].slice(0, 3)]) {
      const mo = S_MONTHS[m[1].slice(0, 3)], y = +m[2];
      return { lo: dayNum(y, mo, 1), hi: dayNum(y, mo, daysInMonth(y, mo)), exact: false, y, m: mo, d: null };
    }

    // DD.MM. -> ignored without year; MM/YYYY
    m = /^(\d{1,2})[./](\d{3,4})$/.exec(s);
    if (m) {
      const mo = +m[1], y = +m[2];
      if (mo >= 1 && mo <= 12) {
        return { lo: dayNum(y, mo, 1), hi: dayNum(y, mo, daysInMonth(y, mo)), exact: false, y, m: mo, d: null };
      }
    }

    // YYYY only
    m = /^(\d{3,4})$/.exec(s);
    if (m) {
      const y = +m[1];
      return { lo: dayNum(y, 1, 1), hi: dayNum(y, 12, 31), exact: false, y, m: null, d: null };
    }

    return null;
  }

  /**
   * Parses a GEDCOM date string into { lo, hi, exact, uncertain, raw }.
   * lo / hi are YYYYMMDD integers (inclusive).
   */
  function parseDateRange(dateStr, includeUncertain) {
    if (!dateStr) return null;
    const raw = String(dateStr).trim();
    if (!raw) return null;
    const s = raw.toUpperCase().replace(/\s+/g, ' ').trim();

    // BET X AND Y
    let m = /^BET(?:WEEN)?\s+(.+?)\s+AND\s+(.+)$/.exec(s);
    if (m) {
      const a = parseSingleDatePart(m[1]);
      const b = parseSingleDatePart(m[2]);
      if (a && b) {
        const lo = Math.min(a.lo, b.lo);
        const hi = Math.max(a.hi, b.hi);
        return { lo, hi, exact: false, uncertain: false, raw };
      }
      return null;
    }

    // FROM X TO Y
    m = /^FROM\s+(.+?)\s+TO\s+(.+)$/.exec(s);
    if (m) {
      const a = parseSingleDatePart(m[1]);
      const b = parseSingleDatePart(m[2]);
      if (a && b) {
        const lo = Math.min(a.lo, b.lo);
        const hi = Math.max(a.hi, b.hi);
        return { lo, hi, exact: false, uncertain: false, raw };
      }
      return null;
    }

    // ABT / EST / CAL / CA / CIRCA / ~
    m = /^(?:ABT|EST|CAL|CA|CIRCA|~)\.?\s+(.+)$/.exec(s);
    if (m) {
      const a = parseSingleDatePart(m[1]);
      if (!a) return null;
      if (includeUncertain) {
        return {
          lo: dayNum(a.y - 2, 1, 1),
          hi: dayNum(a.y + 2, 12, 31),
          exact: false,
          uncertain: true,
          raw
        };
      }
      return { lo: a.lo, hi: a.hi, exact: a.exact, uncertain: true, raw };
    }

    // BEF X
    m = /^BEF(?:ORE)?\.?\s+(.+)$/.exec(s);
    if (m) {
      if (!includeUncertain) return null;
      const a = parseSingleDatePart(m[1]);
      if (!a) return null;
      return { lo: dayNum(a.y - 10, 1, 1), hi: dayNum(a.y - 1, 12, 31), exact: false, uncertain: true, raw };
    }

    // AFT X
    m = /^AFT(?:ER)?\.?\s+(.+)$/.exec(s);
    if (m) {
      if (!includeUncertain) return null;
      const a = parseSingleDatePart(m[1]);
      if (!a) return null;
      return { lo: dayNum(a.y + 1, 1, 1), hi: dayNum(a.y + 10, 12, 31), exact: false, uncertain: true, raw };
    }

    // FROM X (no TO)
    m = /^FROM\s+(.+)$/.exec(s);
    if (m) {
      if (!includeUncertain) return null;
      const a = parseSingleDatePart(m[1]);
      if (!a) return null;
      return { lo: dayNum(a.y, 1, 1), hi: dayNum(a.y + 10, 12, 31), exact: false, uncertain: true, raw };
    }

    // TO X (no FROM)
    m = /^TO\s+(.+)$/.exec(s);
    if (m) {
      if (!includeUncertain) return null;
      const a = parseSingleDatePart(m[1]);
      if (!a) return null;
      return { lo: dayNum(a.y - 10, 1, 1), hi: dayNum(a.y, 12, 31), exact: false, uncertain: true, raw };
    }

    // Plain single date
    const a = parseSingleDatePart(s);
    if (a) return { lo: a.lo, hi: a.hi, exact: a.exact, uncertain: false, raw };
    return null;
  }

  function normText(s) {
    if (typeof norm === 'function') return norm(s);
    return (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/ß/g, 'ss');
  }

  function hasWildcard(s) {
    return typeof s === 'string' && s.indexOf('*') !== -1;
  }

  function escapeRegex(s) {
    return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  }

  function wildcardToRegex(pattern, anchored) {
    const parts = pattern.split('*').map(escapeRegex);
    const body = parts.join('.*');
    return new RegExp(anchored ? '^' + body + '$' : body);
  }

  function matchDateWildcard(storedStr, patternRaw, includeUncertain) {
    if (!storedStr) return false;
    const pat = String(patternRaw || '').trim();
    if (!pat) return false;

    const rng = parseDateRange(storedStr, includeUncertain);
    const p2 = x => String(x).padStart(2, '0');
    const candidates = [];

    if (rng && rng.exact) {
      const y = Math.floor(rng.lo / 10000);
      const m = Math.floor((rng.lo % 10000) / 100);
      const d = rng.lo % 100;
      const yStr = String(y);
      candidates.push(p2(d) + '.' + p2(m) + '.' + yStr);
      candidates.push(d + '.' + m + '.' + yStr);
      candidates.push(yStr + '-' + p2(m) + '-' + p2(d));
    } else if (rng) {
      const y = Math.floor(rng.lo / 10000);
      const m = Math.floor((rng.lo % 10000) / 100);
      const d = rng.lo % 100;
      const yEnd = Math.floor(rng.hi / 10000);
      const mEnd = Math.floor((rng.hi % 10000) / 100);
      const dEnd = rng.hi % 100;
      if (y === yEnd && m === mEnd && d === 1 && dEnd === daysInMonth(y, m)) {
        candidates.push(p2(m) + '.' + y);
        candidates.push(m + '.' + y);
      } else if (y === yEnd && m === 1 && d === 1 && mEnd === 12 && dEnd === 31) {
        candidates.push(String(y));
      } else {
        candidates.push(p2(d) + '.' + p2(m) + '.' + y);
        candidates.push(String(y));
      }
    }

    const fmt = formatSearchDate(storedStr);
    if (fmt) candidates.push(fmt);
    candidates.push(String(storedStr).trim());

    const normPat = normText(pat);
    const re = wildcardToRegex(normPat, true);
    for (const c of candidates) {
      if (re.test(normText(c))) return true;
    }
    return false;
  }

  function formatSearchDate(raw) {
    if (!raw) return '';
    const s = String(raw).trim();
    if (!s) return '';
    const u = s.toUpperCase();
    const prefix = /^(ABT|EST|CAL|CA|CIRCA|~)/.test(u)
      ? (typeof tr === 'function' ? tr('searchDateAbout') : 'about') + ' '
      : /^BEF/.test(u)
        ? (typeof tr === 'function' ? tr('searchDateBefore') : 'before') + ' '
        : /^AFT/.test(u)
          ? (typeof tr === 'function' ? tr('searchDateAfter') : 'after') + ' '
          : '';
    if (prefix) {
      const rest = s.replace(/^(?:ABT|EST|CAL|CA|CIRCA|~|BEF(?:ORE)?|AFT(?:ER)?)\.?\s+/i, '');
      const y = typeof yearOf === 'function' ? yearOf(rest) : (/\d{3,4}/.exec(rest) || [])[0];
      if (y) return prefix + y;
    }
    const p = parseSingleDatePart(s);
    if (p && p.exact) return fmtDayNum(p.lo);
    if (p && p.m) return String(p.m).padStart(2, '0') + '.' + p.y;
    if (p) return String(p.y);
    return s;
  }

  function getSearchCache(p) {
    if (p._searchCache) return p._searchCache;

    const det = p.det || { names: [], notes: [], evs: [], srcs: [] };
    const nameList = (p.names || []).slice();
    for (const n of det.names || []) {
      if (n.v && ['_MARNM', 'NICK', '_AKA', '_FORMERNAME'].includes(n.tag)) {
        nameList.push(n.v);
      }
    }

    const marrDates = [];
    const marrPlaces = [];
    const notesList = (det.notes || []).slice();
    const srcsList = [];
    const resiPlaces = [];
    const occuList = [];
    const reliList = [];
    const educList = [];
    const immiEvents = [];
    const inferredEvents = [];

    for (const s of det.srcs || []) {
      const srcObj = (typeof SRC !== 'undefined' && SRC.get) ? SRC.get(s.id) : null;
      const title = (srcObj && srcObj.title) ? srcObj.title : '';
      const page = s.page || '';
      const combined = [title, page].filter(Boolean).join(' – ');
      if (combined) srcsList.push(combined);
    }

    for (const f of p.fams || []) {
      if (f.marr) {
        if (f.marr.date) marrDates.push(f.marr.date);
        if (f.marr.place) {
          marrPlaces.push(f.marr.place);
          inferredEvents.push({ kind: 'marr', date: f.marr.date || '', place: f.marr.place });
        }
        for (const n of f.marr.notes || []) notesList.push(n);
      }
      if (f.det) {
        for (const n of f.det.notes || []) notesList.push(n);
        for (const e of f.det.evs || []) {
          for (const n of e.notes || []) notesList.push(n);
          if (e.tag === 'MARR' || (e.tag === 'EVEN' && /^(marriage|heirat|marr)$/i.test(e.type || ''))) {
            if (e.date) marrDates.push(e.date);
            if (e.place) {
              marrPlaces.push(e.place);
              inferredEvents.push({ kind: 'marr', date: e.date || '', place: e.place });
            }
          }
        }
      }
    }

    for (const e of det.evs || []) {
      for (const n of e.notes || []) notesList.push(n);
      if (e.tag === 'EVEN' && /^(marriage|heirat|marr)$/i.test(e.type || '')) {
        if (e.date) marrDates.push(e.date);
        if (e.place) {
          marrPlaces.push(e.place);
          inferredEvents.push({ kind: 'marr', date: e.date || '', place: e.place });
        }
      }
      if (e.tag === 'RESI' || e.tag === 'CENS') {
        const txt = [e.place, e.addr].filter(Boolean).join(', ');
        if (txt) resiPlaces.push(txt);
        if (e.place) inferredEvents.push({ kind: 'resi', date: e.date || '', place: e.place });
      }
      if (e.tag === 'OCCU' && e.val) occuList.push(e.val);
      if (e.tag === 'RELI' && e.val) reliList.push(e.val);
      if ((e.tag === 'EDUC' || e.tag === 'GRAD') && e.val) educList.push(e.val);
      if (e.tag === 'DEAT' || e.tag === 'BURI') {
        if (e.place) inferredEvents.push({ kind: e.tag === 'DEAT' ? 'died' : 'buri', date: e.date || '', place: e.place });
      }
      if (e.tag === 'IMMI' || (e.tag === 'EVEN' && /^(arrival|immigration|ankunft|einwanderung)$/i.test(e.type || ''))) {
        immiEvents.push({ date: e.date || '', place: e.place || e.addr || '' });
      }
    }

    const birthPlace = p.bplace || (p.birth && p.birth.place) || '';
    const deathPlace = (p.death && p.death.place) || '';

    const anyParts = [
      ...nameList,
      birthPlace,
      deathPlace,
      ...marrPlaces,
      ...resiPlaces,
      ...occuList,
      ...reliList,
      ...educList,
      ...notesList,
      ...srcsList
    ];

    p._searchCache = {
      anyName: nameList,
      anyNameNorm: nameList.map(normText),
      givenNorm: normText(p.given || ''),
      surnameNorm: normText(p.surname || ''),
      birthDate: p.birth && p.birth.date ? p.birth.date : '',
      deathDate: p.death && p.death.date ? p.death.date : '',
      marrDates,
      birthPlace,
      birthPlaceNorm: normText(birthPlace),
      deathPlace,
      deathPlaceNorm: normText(deathPlace),
      marrPlaces,
      marrPlacesNorm: marrPlaces.map(normText),
      resiPlaces,
      resiPlacesNorm: resiPlaces.map(normText),
      occuList,
      occuNorm: occuList.map(normText),
      reliList,
      reliNorm: reliList.map(normText),
      educList,
      educNorm: educList.map(normText),
      notesList,
      notesNorm: notesList.map(normText),
      srcsList,
      srcsNorm: srcsList.map(normText),
      anyNorm: normText(anyParts.join(' \n ')),
      immiEvents,
      inferredEvents
    };
    return p._searchCache;
  }

  function clearSearchCache(people) {
    if (!people) return;
    for (const p of people) {
      if (p._searchCache) delete p._searchCache;
    }
  }

  function matchDateInterval(storedStr, cond, includeUncertain) {
    if (!storedStr) return false;
    const rng = parseDateRange(storedStr, includeUncertain);
    if (!rng) return false;

    const type = cond.type || 'range';
    const rawVal = String(cond.value || cond.from || '').trim();
    if (type === 'exact') {
      if (hasWildcard(rawVal)) {
        return matchDateWildcard(storedStr, rawVal, includeUncertain);
      }
      const target = parseSingleDatePart(rawVal);
      if (!target || !target.exact || !rng.exact) return false;
      return rng.lo === target.lo && rng.hi === target.hi;
    }
    if (type === 'year') {
      if (hasWildcard(rawVal)) {
        return matchDateWildcard(storedStr, rawVal, includeUncertain);
      }
      const y = parseInt(rawVal, 10);
      if (isNaN(y)) return false;
      const qLo = dayNum(y, 1, 1), qHi = dayNum(y, 12, 31);
      return rng.lo <= qHi && rng.hi >= qLo;
    }
    // range
    let qLo = -99999999, qHi = 99999999;
    if (cond.from !== undefined && String(cond.from).trim() !== '') {
      const pFrom = parseSingleDatePart(cond.from);
      if (pFrom) qLo = pFrom.lo;
      else return false;
    }
    if (cond.to !== undefined && String(cond.to).trim() !== '') {
      const pTo = parseSingleDatePart(cond.to);
      if (pTo) qHi = pTo.hi;
      else return false;
    }
    return rng.lo <= qHi && rng.hi >= qLo;
  }

  function matchImmigration(p, cond, includeUncertain) {
    const targetRaw = String(cond.value || cond.country || '').trim();
    const hasCountry = !!targetRaw;
    const resolveFn = (typeof resolveCountry === 'function') ? resolveCountry : (() => null);
    const targetCanon = hasCountry ? (resolveFn(targetRaw, typeof aliases !== 'undefined' ? aliases : null) || targetRaw) : '';
    const targetNorm = hasCountry ? normText(targetCanon) : '';
    const c = getSearchCache(p);

    const hasYearRange = (cond.from && String(cond.from).trim() !== '') || (cond.to && String(cond.to).trim() !== '');
    const dateOk = (dateStr) => {
      if (!hasYearRange) return true;
      return matchDateInterval(dateStr, { type: 'range', from: cond.from, to: cond.to }, includeUncertain);
    };

    // 1. Recorded evidence (IMMI / Arrival)
    for (const ev of c.immiEvents) {
      if (hasCountry) {
        if (!ev.place) continue;
        const evCanon = resolveFn(ev.place, typeof aliases !== 'undefined' ? aliases : null);
        if (!evCanon || normText(evCanon) !== targetNorm) continue;
      }
      if (dateOk(ev.date)) {
        const dTxt = ev.date ? formatSearchDate(ev.date) : '';
        const lbl = (typeof tr === 'function' ? tr('searchReasonImmi') : 'Immigration');
        const reason = lbl + (dTxt ? ' ' + dTxt : '') + (ev.place ? ', ' + ev.place : '');
        return { empty: false, match: true, reason };
      }
    }

    // 2. Inferred evidence (optional)
    if (cond.inferred) {
      const birthCanon = (p.cc && p.cc !== '-' && p.cc !== '?') ? p.cc : resolveFn(c.birthPlace, typeof aliases !== 'undefined' ? aliases : null);
      if (birthCanon) {
        const birthNorm = normText(birthCanon);
        if (!hasCountry || birthNorm !== targetNorm) {
          for (const ev of c.inferredEvents) {
            const evCanon = resolveFn(ev.place, typeof aliases !== 'undefined' ? aliases : null);
            if (!evCanon) continue;
            const evNorm = normText(evCanon);
            const countryMatch = hasCountry ? (evNorm === targetNorm) : (evNorm !== birthNorm);
            if (countryMatch && dateOk(ev.date)) {
              const dTxt = ev.date ? formatSearchDate(ev.date) : '';
              const evWord = ev.kind === 'marr'
                ? (typeof tr === 'function' ? tr('searchEvMarried') : 'married')
                : ev.kind === 'died'
                  ? (typeof tr === 'function' ? tr('searchEvDied') : 'died')
                  : ev.kind === 'buri'
                    ? (typeof tr === 'function' ? tr('searchEvBuried') : 'buried')
                    : (typeof tr === 'function' ? tr('searchEvResi') : 'resided');
              const bornWord = typeof tr === 'function' ? tr('searchEvBornIn') : 'born in';
              const inWord = typeof tr === 'function' ? tr('searchEvIn') : 'in';
              const reason = bornWord + ' ' + birthCanon + ', ' + evWord + (dTxt ? ' ' + dTxt : '') + ' ' + inWord + ' ' + evCanon;
              return { empty: false, match: true, reason };
            }
          }
        }
      }
    }

    return { empty: false, match: false, reason: '' };
  }

  function isConditionEmpty(cond) {
    if (!cond || !cond.field) return true;
    if (cond.field === 'birth' || cond.field === 'death' || cond.field === 'marriage') {
      if (cond.type === 'exact' || cond.type === 'year') {
        return !String(cond.value || cond.from || '').trim();
      }
      return !String(cond.from || '').trim() && !String(cond.to || '').trim();
    }
    if (cond.field === 'sex') return !cond.value;
    if (cond.field === 'immigration') return false;
    return false;
  }

  function evalCondition(p, cond, includeUncertain) {
    if (isConditionEmpty(cond)) return { empty: true, match: true, reason: '' };
    const c = getSearchCache(p);
    const f = cond.field;
    let matched = false;
    let reason = '';

    if (f === 'birth') {
      matched = matchDateInterval(c.birthDate, cond, includeUncertain);
    } else if (f === 'death') {
      matched = matchDateInterval(c.deathDate, cond, includeUncertain);
    } else if (f === 'marriage') {
      for (const d of c.marrDates) {
        if (matchDateInterval(d, cond, includeUncertain)) {
          matched = true;
          const evW = typeof tr === 'function' ? tr('searchEvMarried') : 'married';
          reason = evW + ' ' + formatSearchDate(d);
          break;
        }
      }
    } else if (f === 'sex') {
      matched = p.sex === cond.value;
    } else if (f === 'immigration') {
      const r = matchImmigration(p, cond, includeUncertain);
      matched = r.match;
      reason = r.reason || '';
    } else {
      const q = normText(cond.value || '').trim();
      const qRe = (q && hasWildcard(q)) ? wildcardToRegex(q, false) : null;
      const matchStr = (s) => {
        const str = (s || '').trim();
        if (str === '') return false;
        if (!q) return true;
        return qRe ? qRe.test(str) : str.includes(q);
      };
      if (f === 'anyName') {
        for (let i = 0; i < c.anyNameNorm.length; i++) {
          if (matchStr(c.anyNameNorm[i])) {
            matched = true;
            if (i > 0) reason = c.anyName[i];
            break;
          }
        }
      } else if (f === 'givenName') {
        matched = matchStr(c.givenNorm);
      } else if (f === 'surname') {
        matched = matchStr(c.surnameNorm);
      } else if (f === 'birthPlace') {
        matched = matchStr(c.birthPlaceNorm);
        if (matched) reason = c.birthPlace;
      } else if (f === 'deathPlace') {
        matched = matchStr(c.deathPlaceNorm);
        if (matched) reason = c.deathPlace;
      } else if (f === 'marrPlace') {
        for (let i = 0; i < c.marrPlacesNorm.length; i++) {
          if (matchStr(c.marrPlacesNorm[i])) {
            matched = true;
            const evW = typeof tr === 'function' ? tr('searchEvMarried') : 'married';
            reason = evW + ' ' + (typeof tr === 'function' ? tr('searchEvIn') : 'in') + ' ' + c.marrPlaces[i];
            break;
          }
        }
      } else if (f === 'residence') {
        for (let i = 0; i < c.resiPlacesNorm.length; i++) {
          if (matchStr(c.resiPlacesNorm[i])) {
            matched = true;
            reason = c.resiPlaces[i];
            break;
          }
        }
      } else if (f === 'occupation') {
        for (let i = 0; i < c.occuNorm.length; i++) {
          if (matchStr(c.occuNorm[i])) { matched = true; reason = c.occuList[i]; break; }
        }
      } else if (f === 'religion') {
        for (let i = 0; i < c.reliNorm.length; i++) {
          if (matchStr(c.reliNorm[i])) { matched = true; reason = c.reliList[i]; break; }
        }
      } else if (f === 'education') {
        for (let i = 0; i < c.educNorm.length; i++) {
          if (matchStr(c.educNorm[i])) { matched = true; reason = c.educList[i]; break; }
        }
      } else if (f === 'notes') {
        for (let i = 0; i < c.notesNorm.length; i++) {
          if (matchStr(c.notesNorm[i])) {
            matched = true;
            const t = c.notesList[i];
            reason = t.length > 90 ? t.slice(0, 88) + '…' : t;
            break;
          }
        }
      } else if (f === 'sources') {
        for (let i = 0; i < c.srcsNorm.length; i++) {
          if (matchStr(c.srcsNorm[i])) {
            matched = true;
            const t = c.srcsList[i];
            reason = t.length > 90 ? t.slice(0, 88) + '…' : t;
            break;
          }
        }
      } else if (f === 'anyField') {
        matched = matchStr(c.anyNorm);
      }
    }

    if (cond.not) {
      return { empty: false, match: !matched, reason: '' };
    }
    return { empty: false, match: matched, reason: matched ? reason : '' };
  }

  /**
   * Runs the query across all people and returns [{ p, reasons }].
   */
  function runSearch(people, query) {
    if (!people || !people.length || !query || !Array.isArray(query.groups)) return [];
    const includeUncertain = !!query.includeUncertain;
    const topOp = (query.op || 'and').toLowerCase() === 'or' ? 'or' : 'and';

    const activeGroups = [];
    for (const g of query.groups) {
      const conds = (g.conds || []).filter(c => !isConditionEmpty(c));
      if (conds.length) activeGroups.push({ op: (g.op || 'and').toLowerCase() === 'or' ? 'or' : 'and', conds });
    }
    if (!activeGroups.length) return [];

    const results = [];
    for (const p of people) {
      const reasons = [];
      let topMatch = topOp === 'and';

      for (const g of activeGroups) {
        let gMatch = g.op === 'and';
        const gReasons = [];

        for (const cond of g.conds) {
          const r = evalCondition(p, cond, includeUncertain);
          if (r.match && r.reason && !gReasons.includes(r.reason)) gReasons.push(r.reason);
          if (g.op === 'and') {
            if (!r.match) { gMatch = false; break; }
          } else {
            if (r.match) { gMatch = true; }
          }
        }

        if (gMatch) {
          for (const rr of gReasons) if (!reasons.includes(rr)) reasons.push(rr);
        }

        if (topOp === 'and') {
          if (!gMatch) { topMatch = false; break; }
        } else {
          if (gMatch) { topMatch = true; }
        }
      }

      if (topMatch) results.push({ p, reasons });
    }

    return results;
  }

  global.parseDateRange = parseDateRange;
  global.matchImmigration = matchImmigration;
  global.runSearch = runSearch;
  global.clearSearchCache = clearSearchCache;
  global.formatSearchDate = formatSearchDate;
})(typeof window !== 'undefined' ? window : globalThis);
