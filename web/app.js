import createVerovioModule from "https://cdn.jsdelivr.net/npm/verovio@6.4.1/dist/verovio-module.mjs";
import { VerovioToolkit } from "https://cdn.jsdelivr.net/npm/verovio@6.4.1/dist/verovio.mjs";

/* ───────── 음악 계산 ───────── */
// 표시용 / Verovio transpose 용 키 이름 (pitch class 0=C)
const KEY_LABEL = ["C", "D♭", "D", "E♭", "E", "F", "F♯", "G", "A♭", "A", "B♭", "B"];
const KEY_VRV = ["C", "Db", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"];
const FIFTHS_LABEL = { "-7": "C♭", "-6": "G♭", "-5": "D♭", "-4": "A♭", "-3": "E♭", "-2": "B♭", "-1": "F",
  0: "C", 1: "G", 2: "D", 3: "A", 4: "E", 5: "B", 6: "F♯", 7: "C♯" };
const pcOf = (fifths) => (((fifths * 7) % 12) + 12) % 12;
const mod12 = (n) => ((n % 12) + 12) % 12;
// 단조 곡은 조표가 같은 나란한조 이름으로 표시 (Verovio에는 장조 이름으로 넘김)
const MINOR_LABEL = ["Am", "B♭m", "Bm", "Cm", "C♯m", "Dm", "D♯m", "Em", "Fm", "F♯m", "Gm", "G♯m"];
const MINOR_FIFTHS_LABEL = { "-7": "A♭m", "-6": "E♭m", "-5": "B♭m", "-4": "Fm", "-3": "Cm", "-2": "Gm", "-1": "Dm",
  0: "Am", 1: "Em", 2: "Bm", 3: "F♯m", 4: "C♯m", 5: "G♯m", 6: "D♯m", 7: "A♯m" };
/** pc = 조표 기준 장조 으뜸음 */
const labelOf = (song, pc) => (song.minor ? MINOR_LABEL : KEY_LABEL)[pc];
const origLabel = (song) => (song.minor ? MINOR_FIFTHS_LABEL : FIFTHS_LABEL)[song.fifths];
const keyName = (song, shift = 0) => (shift === 0 ? origLabel(song) : labelOf(song, mod12(pcOf(song.fifths) + shift)));

/** shift(반음, -11..11) → Verovio transpose 옵션. "+G" = 위쪽 G, "-G" = 아래쪽 G */
function transposeOpt(song, shift) {
  if (shift === 0) return "";
  return (shift > 0 ? "+" : "-") + KEY_VRV[mod12(pcOf(song.fifths) + shift)];
}

/* 곡 중간 전조 보정
   Verovio transpose는 첫 조표 기준 간격(5도권 차이)을 뒤 조표에도 그대로 더한다.
   예) B♭→B 전조 곡을 반음 내리면(B♭→A, +5) 뒤 B(♯5)가 A♯(♯10)이 된다.
   → 뒤 조표 구간을 조옮김 결과 조표가 가장 작아지도록 원본에서 미리 이명동음 조로 바꿔 적는다(B → C♭).
   조표 ±12(5도권 한 바퀴) = 음이름 한 글자 이동: 올림(♯)→내림(♭) 쪽은 글자 위로(B→C♭), 반대는 아래로. */
const VRV_FIFTHS = { C: 0, Db: -5, D: 2, Eb: -3, E: 4, F: -1, "F#": 6, G: 1, Ab: -4, A: 3, Bb: -2, B: 5 };
const STEPS = "CDEFGAB";
const STEP_PC = [0, 2, 4, 5, 7, 9, 11];
const ACC_NAME = { "-2": "flat-flat", "-1": "flat", 0: "natural", 1: "sharp", 2: "double-sharp" };

/** el(<pitch>/<root>/<bass>) 음이름을 k 바퀴(-1: ♯→♭ 쪽, +1: ♭→♯ 쪽) 이명동음으로 바꾼다 */
function respellPitch(el, pre, k) {
  const child = (name) => [...el.children].find((c) => c.tagName === pre + name);
  const stepEl = child("step");
  if (!stepEl) return;
  const i = STEPS.indexOf(stepEl.textContent.trim());
  const ni = (i - k + 7) % 7; // k=-1 → 다음 글자, k=+1 → 앞 글자
  const gap = k < 0 ? mod12(STEP_PC[ni] - STEP_PC[i]) : mod12(STEP_PC[i] - STEP_PC[ni]);
  let alterEl = child("alter");
  const alter = (alterEl ? Math.round(+alterEl.textContent) : 0) + (k < 0 ? -gap : gap);
  stepEl.textContent = STEPS[ni];
  if (alter === 0) alterEl?.remove();
  else {
    if (!alterEl) {
      alterEl = el.ownerDocument.createElement(pre + "alter");
      stepEl.after(alterEl);
    }
    alterEl.textContent = String(alter);
  }
  const octEl = child("octave"); // <pitch>만: B→C♭은 한 옥타브 위 글자, C→B♯은 아래
  if (octEl && ((k < 0 && ni === 0) || (k > 0 && i === 0))) octEl.textContent = String(+octEl.textContent - k);
  const acc = pre === "" && [...el.parentNode.children].find((c) => c.tagName === "accidental");
  if (acc && ACC_NAME[alter]) acc.textContent = ACC_NAME[alter];
}

/** 5도권 위치(line of fifths): C=0, G=1, F=-1, ♯ 하나당 +7 — Verovio는 조옮김 간격 d를 이 값에 더한다 */
const LOF_STEP = { F: -1, C: 0, G: 1, D: 2, A: 3, E: 4, B: 5 };
const lofOf = (el, pre) => {
  const get = (name) => [...el.children].find((c) => c.tagName === pre + name)?.textContent.trim();
  return LOF_STEP[get("step")] + 7 * Math.round(+(get("alter") || 0));
};

// 글자(<words>)로 적힌 괄호 코드: "(D/F♯)", "(Asus4)", "(Gm7/B♭) (last time play)". "(Bridge)" 같은 말은 걸리지 않게 코드 품질 글자만 허용
const WORD_CHORD = /\(([A-G])([♯♭#b]?)((?:maj|min|dim|aug|sus|add|m|M|°|ø|[♯♭#b]?\d+)*)(?:\/([A-G])([♯♭#b]?))?\)/g;
/** 음이름을 5도권에서 d만큼 옮긴 이름. 흔한 이름(G♭~A♯) 밖이면 이명동음으로 */
function shiftName(step, acc, d) {
  let n = LOF_STEP[step] + (acc === "" ? 0 : /[♯#]/.test(acc) ? 7 : -7) + d;
  if (n > 10) n -= 12; else if (n < -6) n += 12;
  return "FCGDAEB"[(n + 8) % 7] + (n > 5 ? "♯" : n < -1 ? "♭" : "");
}

/**
 * 조옮김 전 MusicXML 보정 (shift≠0일 때만)
 * 1) 곡 중간 전조: 뒤 조표 구간을 조옮김 결과 조표가 가장 작아지는 이명동음 조로 바꿔 적는다.
 * 2) 코드명: 조옮김 결과가 F♭·C♭·E♯·B♯·겹올림/겹내림(5도권 G♭~A♯ 밖)이 되면 같은 소리의 흔한 이름으로
 *    (예: B장조 원본 F°7을 반음 내리면 F♭°7 → E°7). 원래 조에서는 원본 표기를 그대로 둔다.
 * 3) 글자로 적힌 괄호 코드: Verovio가 옮기지 않으므로 조옮김 결과 이름으로 직접 바꿔 적는다.
 */
function respellKeyChanges(xml, song, shift) {
  if (!shift) return xml;
  const keyChange = new Set(xml.match(/<fifths>\s*-?\d+/g)).size >= 2;
  if (!keyChange && !xml.includes("<harmony")) return xml;
  const d = VRV_FIFTHS[KEY_VRV[mod12(pcOf(song.fifths) + shift)]] - song.fifths;
  const doc = new DOMParser().parseFromString(xml, "application/xml");
  if (doc.getElementsByTagName("parsererror").length) return xml;
  let k = 0, changed = false;
  for (const el of doc.querySelectorAll("key, pitch, root, bass, words")) { // 문서 순서, 고정 목록
    const tag = el.tagName;
    if (tag === "key") {
      const fEl = [...el.children].find((c) => c.tagName === "fifths");
      if (!fEl || !keyChange) continue;
      const f = +fEl.textContent;
      // 조옮김 후 조표 개수가 가장 적은 표기 (같으면 원래 표기 유지)
      const best = [f, f - 12, f + 12].reduce((a, b) => (Math.abs(b + d) < Math.abs(a + d) ? b : a));
      k = (best - f) / 12;
      if (k) { fEl.textContent = String(best); changed = true; }
    } else if (tag === "pitch") {
      if (k) respellPitch(el, "", k);
    } else if (tag === "words") {
      const text = el.textContent.replace(WORD_CHORD, (_, s, a, q, bs, ba) =>
        `(${shiftName(s, a, 12 * k + d)}${q}${bs ? "/" + shiftName(bs, ba, 12 * k + d) : ""})`);
      if (text !== el.textContent) { el.textContent = text; changed = true; }
    } else {
      const pre = tag + "-";
      if (k) respellPitch(el, pre, k);
      const out = lofOf(el, pre) + d; // 조옮김 결과 코드 근음/베이스의 5도권 위치
      if (Number.isNaN(out)) continue;
      const kk = out > 10 ? -1 : out < -6 ? 1 : 0; // A♯(10) 초과·G♭(-6) 미만 → 한 바퀴 이명동음
      if (kk) { respellPitch(el, pre, kk); changed = true; }
    }
  }
  return changed ? new XMLSerializer().serializeToString(doc) : xml;
}

/* ───────── 초성 검색 ───────── */
const CHO = "ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ";
const choseong = (s) => [...s].map((c) => {
  const code = c.charCodeAt(0) - 0xac00;
  return code >= 0 && code < 11172 ? CHO[Math.floor(code / 588)] : c;
}).join("");
const norm = (s) => (s || "").normalize("NFC").toLowerCase().replace(/\s+/g, "");
const isChoQuery = (q) => /^[ㄱ-ㅎ]+$/.test(q);

/* ───────── 상태 ───────── */
const $ = (id) => document.getElementById(id);
// view: "score" = MuseScore와 같은 줄·페이지 구성, "large" = 다시 배치해 음표·글자를 크게
const state = { songs: [], cat: "all", q: "", current: null, shift: 0, zoom: 1, cursor: -1, renderId: 0, view: "score",
  // 예배 콘티: services = 서버의 예배별 목록, service = 고른 예배, set = 지금 보는 곡의 콘티 안 순서(콘티에서 열었을 때만)
  services: [], editable: false, service: "sunday", set: null, editing: false };
const store = {
  get(k, d) { try { const v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* 저장 불가 환경 무시 */ } },
};
const savedShift = (id) => store.get("shift:" + id, 0);

let tkPromise = null;
function toolkit() {
  tkPromise ??= createVerovioModule().then((m) => new VerovioToolkit(m));
  return tkPromise;
}
const xmlCache = new Map();
async function loadXml(song) {
  if (!xmlCache.has(song.xml)) {
    xmlCache.set(song.xml, fetch(song.xml).then((r) => { if (!r.ok) throw new Error(r.statusText); return r.text(); }));
  }
  return xmlCache.get(song.xml);
}

/* ───────── 목록 ───────── */
function matches(song, q) {
  if (!q) return true;
  const hay = norm(`${song.title} ${song.subtitle} ${song.composer}`);
  if (/^\d+$/.test(q)) return String(song.number ?? "") === q || String(song.number ?? "").startsWith(q) || hay.includes(q);
  if (isChoQuery(q)) return choseong(norm(song.title)).includes(q) || choseong(hay).includes(q);
  return hay.includes(q);
}
const sorters = {
  hymn: (a, b) => (a.number ?? 1e9) - (b.number ?? 1e9) || a.title.localeCompare(b.title, "ko"),
  ccm: (a, b) => a.title.localeCompare(b.title, "ko"),
  choir: (a, b) => a.title.localeCompare(b.title, "ko"),
};

function visibleSongs() {
  const q = norm(state.q);
  return Object.keys(sorters)
    .filter((c) => state.cat === "all" || state.cat === c)
    .flatMap((c) => state.songs.filter((s) => s.category === c && matches(s, q)).sort(sorters[c]));
}

function esc(s) { return (s || "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c])); }
function highlight(text, q) {
  if (!q || isChoQuery(q) || /^\d+$/.test(q)) return esc(text);
  const i = norm(text).indexOf(q);
  if (i < 0) return esc(text);
  // 공백 제거 기준 인덱스를 원문 인덱스로 변환
  const map = []; [...text.normalize("NFC")].forEach((c, k) => { if (!/\s/.test(c)) map.push(k); });
  const chars = [...text.normalize("NFC")];
  const a = map[i], b = map[i + q.length - 1] + 1;
  return esc(chars.slice(0, a).join("")) + "<mark>" + esc(chars.slice(a, b).join("")) + "</mark>" + esc(chars.slice(b).join(""));
}

function renderList() {
  const q = norm(state.q);
  for (const b of $("tabs").children) {
    const c = b.dataset.cat;
    b.classList.toggle("on", c === state.cat);
    b.querySelector("span").textContent = c === "set" ? ""
      : state.songs.filter((s) => (c === "all" || s.category === c) && matches(s, q)).length;
  }
  if (state.cat === "set") return renderSetList();
  const songs = visibleSongs();
  const ul = $("list");
  if (!songs.length) {
    const emptyCat = state.cat !== "all" && !state.songs.some((s) => s.category === state.cat);
    ul.innerHTML = `<li class="none">${emptyCat
      ? `아직 악보가 없습니다.<br><code>${state.cat}/</code> 폴더에 MusicXML을 넣어 주세요.`
      : "검색 결과가 없습니다."}</li>`;
    return;
  }
  let html = "", lastCat = null;
  songs.forEach((s, i) => {
    if (state.cat === "all" && s.category !== lastCat) {
      html += `<li class="group-title">${s.categoryLabel}</li>`;
      lastCat = s.category;
    }
    const shift = savedShift(s.id);
    const key = shift ? `${keyName(s)} → ${keyName(s, shift)}` : keyName(s);
    const sub = [s.subtitle, s.composer].filter(Boolean).join(" · ");
    html += `<li class="song${state.current?.id === s.id ? " active" : ""}${i === state.cursor ? " cursor" : ""}" data-id="${esc(s.id)}">
      ${s.category === "hymn" ? `<span class="num">${s.number ?? ""}</span>` : ""}
      <div class="body"><div class="t">${highlight(s.title, q)}</div>${sub ? `<div class="s">${highlight(sub, q)}</div>` : ""}</div>
      <span class="key${shift ? " changed" : ""}" title="${shift ? "마지막으로 본 조" : "원조"}">${key}</span>
    </li>`;
  });
  ul.innerHTML = html;
  ul.querySelector(".cursor")?.scrollIntoView({ block: "nearest" });
}

/* ───────── 악보 ───────── */
function renderKeys() {
  const song = state.current;
  const origPc = pcOf(song.fifths);
  const curPc = mod12(origPc + state.shift);
  $("keys").innerHTML = KEY_LABEL.map((_, pc) => {
    const label = pc === origPc ? origLabel(song) : labelOf(song, pc);
    return `<button data-pc="${pc}" class="${pc === curPc ? "on" : ""} ${pc === origPc ? "orig" : ""}" title="${pc === origPc ? "원조" : ""}">${label}</button>`;
  }).join("");
  const [lo, hi] = $("dir").children;
  lo.disabled = hi.disabled = state.shift === 0;
  lo.classList.toggle("on", state.shift < 0);
  hi.classList.toggle("on", state.shift > 0);
  $("shiftInfo").textContent = state.shift ? `${state.shift > 0 ? "+" : "−"}${Math.abs(state.shift)}반음` : "원조";
  $("reset").disabled = state.shift === 0;
}

function setBusy(text) {
  $("busy").hidden = !text;
  if (text) $("busyText").textContent = text;
}

/** MusicXML <defaults>의 용지·여백·악보 크기를 Verovio 옵션(0.1mm 단위)으로. 없으면 A4 기본값 */
function pageLayout(xml) {
  const num = (tag) => { const m = xml.match(new RegExp(`<${tag}>\\s*([\\d.]+)\\s*<`)); return m ? parseFloat(m[1]) : null; };
  const mm = num("millimeters") ?? 7, tenths = num("tenths") ?? 40;
  const k = (mm / tenths) * 10; // tenths → 0.1mm
  const v = (tag, d) => Math.round((num(tag) ?? d) * k);
  const options = {
    pageWidth: v("page-width", 1200), pageHeight: v("page-height", 1697),
    pageMarginLeft: v("left-margin", 85.7), pageMarginRight: v("right-margin", 85.7),
    pageMarginTop: v("top-margin", 85.7), pageMarginBottom: v("bottom-margin", 85.7),
    // Verovio unit = 줄 간격의 절반(0.1mm). MusicXML 줄 간격 = 10 tenths
    unit: Math.max(4.5, Math.min(12, (mm / tenths) * 10 * 10 / 2)),
  };
  // MuseScore 내보내기는 줄 나눔이 없으면 "전체가 한 줄"이라는 뜻이므로 그 경우에도 줄 나눔을 따른다
  const museScore = /<software>\s*MuseScore/.test(xml);
  return { options, hasSystemBreaks: museScore || /new-(system|page)="yes"/.test(xml) };
}

/** 첫 파트 기준, 파일에 적힌 줄 나눔대로라면 생기는 줄 수 (줄 나눔 정보가 없으면 0) */
function systemCount(xml, page) {
  const part = xml.split(/<part\s+id=/)[1];
  if (!part || !page.hasSystemBreaks) return 0;
  return (part.match(/<print[^>]*new-(system|page)="yes"/g)?.length ?? 0) + 1;
}
const countSystems = (svgs) => svgs.reduce((n, s) => n + (s.match(/class="system"/g)?.length ?? 0), 0);

// 가사는 굵은 고딕. SVG 안에 넣어야 PDF/PNG로 내보낼 때도 적용된다
const GOTHIC = `"Apple SD Gothic Neo", "Malgun Gothic", "Noto Sans KR", "Nanum Gothic", sans-serif`;
const LYRIC_STYLE = `<style>.verse text, .verse tspan, .label text, .label tspan, .title-big { font-family: ${GOTHIC}; font-weight: 700; }</style>`;
// 제목 = 머리글(pgHead)에서 가운데 정렬된 첫 글자. MuseScore 제목 크기(22pt ≈ 7.8mm, SVG 단위 0.01mm)로 키우고 굵게
const TITLE_SIZE = 780;
const styleSvg = (svg, titleSize = TITLE_SIZE) => svg
  .replace(/(<svg\b[^>]*>)/, `$1${LYRIC_STYLE}`)
  .replace(/(class="pgHead[^"]*">[\s\S]*?text-anchor="middle"[\s\S]*?<tspan font-size=")\d+(px")/,
    `$1${Math.round(titleSize)}$2 class="title-big"`);

/**
 * 가사 앞의 절 번호("2.전")를 번호와 글자로 미리 나눠 둔다.
 * Verovio가 절 번호를 떼어 낼 때 UTF-8 바이트 0xA0을 NBSP로 오인해 '전'(EC A0 84)·'신'(EC 8B A0) 같은 글자를 깨뜨리기 때문.
 * <elision>으로 이으면 Verovio가 앞부분을 절 번호(label)로, 뒷부분을 가사로 그대로 받는다.
 */
/**
 * MuseScore가 내보낸 코드 표기를 Verovio가 원본대로 그리도록 고친다.
 * Verovio는 <kind text>를 그대로 찍고 <degree>를 괄호로 덧붙이는데, MuseScore는 sus4를 text="4"로 내보내
 *   Dsus4 → "D4", D(sus4) → "D4", F7(sus4) → text="74" + 7도 degree → "F74(7)",
 *   F°7 → text="7" use-symbols → "F7" 로 그려진다.
 */
const fixChordKinds = (xml) =>
  xml.replace(/<harmony\b[\s\S]*?<\/harmony>/g, (h) => {
    const sus = h.match(/<kind text="(7?)4"( parentheses-degrees="yes")?>suspended-fourth<\/kind>/);
    if (sus) {
      const [, seven, paren] = sus;
      h = h.replace(sus[0], `<kind text="${seven}${paren ? "(sus4)" : "sus4"}">suspended-fourth</kind>`);
      // text="74"에 딸린 7도 추가 degree는 위 글자에 이미 들어갔으므로 뺀다
      if (seven) h = h.replace(/<degree>\s*<degree-value>7<\/degree-value>\s*(<degree-alter>0<\/degree-alter>\s*)?<degree-type>add<\/degree-type>\s*<\/degree>/, "");
    }
    // 괄호 변화음: F#7(#11) → Verovio는 "F#7(add#11)"로 그림 → 글자로 합쳐 원본대로 "(#11)"
    const kind = h.match(/<kind text="([^"]*)" parentheses-degrees="yes">([^<]*)<\/kind>/);
    const degs = [...h.matchAll(/<degree>[\s\S]*?<\/degree>/g)].map((m) => m[0]);
    if (kind && degs.length) {
      const txt = degs.map((d) => {
        const v = d.match(/<degree-value>(\d+)/)?.[1];
        const a = +(d.match(/<degree-alter>(-?\d+)/)?.[1] || 0);
        const sub = /<degree-type>subtract/.test(d);
        return (sub ? "no" : "") + (a > 0 ? "#" : a < 0 ? "b" : "") + v;
      }).join(",");
      h = h.replace(kind[0], `<kind text="${kind[1]}(${txt})">${kind[2]}</kind>`);
      for (const d of degs) h = h.replace(d, "");
    }
    return h.replace('<kind text="7" use-symbols="yes">diminished-seventh</kind>', '<kind text="°7">diminished-seventh</kind>');
  });

const fixVerseLabels = (xml) =>
  xml.replace(/<text>(\s*\d+\.)\s*([^<]+)<\/text>/g, "<text>$1</text><elision> </elision><text>$2</text>");

/** MuseScore는 𝄋·𝄌를 <segno/>·<coda/> 대신 SMuFL 글자(U+E047·U+E048) 한 글자짜리 <words>로 내보낸다.
 *  Verovio는 그 글자를 일반 글꼴로 그려 빈 네모가 되므로 원래 기호 요소로 바꾼다 */
const fixRepeatSigns = (xml) =>
  xml.replace(/<direction-type>\s*<words[^>]*>\s*([\uE047\uE048])\s*<\/words>\s*<\/direction-type>/g,
    (_, c) => `<direction-type>${c === "\uE047" ? "<segno/>" : "<coda/>"}</direction-type>`);

// 데스크톱에서 A4 한 장이 보이는 폭(.page 최대 폭, style.css와 같게)
const DESKTOP_PAGE_PX = 820;
/** 지금 화면에서 악보 한 장이 차지하는 폭(px) */
const viewWidth = () => {
  const el = $("pages");
  const pad = parseFloat(getComputedStyle(el).paddingLeft) * 2 || 0;
  return Math.max(200, Math.min(DESKTOP_PAGE_PX, el.clientWidth - pad));
};

/**
 * 실제 글꼴로 화면 밖에 그려서 가사가 읽기 어려운 곳을 센다.
 * - overlap: 같은 줄에서 옆 가사와 겹치거나 붙은 가사 글자 수 (가로)
 * - tight: 바로 위 음표 머리·꼬리·덧줄 등에 붙거나 겹친 가사 글자 수 (세로)
 * Verovio는 자기 기본 글꼴 크기로 가사 자리를 잡는데, 화면에서는 굵은 한글 고딕이라 글자가 더 크다. 그래서 그린 뒤에 잰다.
 */
const NOTE_PARTS = ".notehead, .stem, .flag, .beam, .ledgerLines, .accid, .dots";
function measureLyrics(svgs, width) {
  const box = document.createElement("div");
  box.style.cssText = `position:absolute;left:-10000px;top:0;width:${width}px;visibility:hidden`;
  box.innerHTML = svgs.map((s) => `<div class="page">${s}</div>`).join("");
  document.body.appendChild(box);
  let overlap = 0, tight = 0, collide = 0;
  for (const svg of box.querySelectorAll(".page > svg")) {
    const parts = [...svg.querySelectorAll(NOTE_PARTS)].map((e) => e.getBoundingClientRect()).filter((b) => b.width || b.height);
    const rows = new Map();
    for (const t of svg.querySelectorAll(".syl text")) {
      const b = t.getBoundingClientRect();
      if (!b.width) continue;
      const k = Math.round(b.y);
      if (!rows.has(k)) rows.set(k, []);
      rows.get(k).push(b);
      // 세로: 글자와 가로로 겹치는 음표 부분 중 글자 위쪽에서 끝나는 것(아랫변이 글자 가운데보다 위)이
      // 글자 윗변에서 글자 높이의 20% 안까지 내려오면 붙은 것으로 본다.
      // 아래 오선(찬송가 4성부)에서 위로 올라온 꼬리처럼 글자 아래쪽에 걸친 것은 여백으로 해결되지 않으므로 세지 않는다
      const need = b.height * 0.2, mid = b.top + b.height / 2;
      if (parts.some((n) => n.right > b.left && n.left < b.right && n.bottom < mid && n.bottom > b.top - need)) tight++;
    }
    for (const r of rows.values()) {
      r.sort((a, b) => a.x - b.x);
      // 붙어 있어도 읽기 어려우므로 글자 높이의 15%만큼은 떨어져 있어야 통과
      for (let i = 1; i < r.length; i++) {
        if (r[i].x < r[i - 1].right + r[i].height * 0.15) overlap++;
        if (r[i].x < r[i - 1].right) collide++; // 실제로 글자끼리 겹치거나 맞닿음
      }
    }
  }
  box.remove();
  return { overlap, tight, collide };
}

/** 실제로 그려서, 오른쪽 여백(마지막 세로줄) 밖으로 삐져나간 음표·가사가 있는지 */
function overflowsRight(svgs, width) {
  const box = document.createElement("div");
  box.style.cssText = `position:absolute;left:-10000px;top:0;width:${width}px;visibility:hidden`;
  box.innerHTML = svgs.map((s) => `<div class="page">${s}</div>`).join("");
  document.body.appendChild(box);
  let over = false;
  for (const sys of box.querySelectorAll(".system")) {
    const lines = [...sys.querySelectorAll(".barLine")].map((e) => e.getBoundingClientRect().right).filter(Boolean);
    if (!lines.length) continue;
    const edge = Math.max(...lines) + 2;
    if ([...sys.querySelectorAll(`${NOTE_PARTS}, .syl text`)].some((e) => e.getBoundingClientRect().right > edge)) { over = true; break; }
  }
  box.remove();
  return over;
}

/**
 * 가사 위 여백(lyricTopMinMargin)을 작은 값부터 올려 가며 그려 보고, 가사가 위 음표에 붙지 않는 가장 작은 값을 고른다.
 * 낮은 음(덧줄)이 없는 곡은 촘촘하게, 있는 곡만 필요한 만큼 벌어진다. draw(여백) → svgs
 */
const LYRIC_TOPS = [3, 4, 5, 6, 8];
// '원본' 보기에서 줄 안 간격 배분 후보 (Verovio 기본 0.6 → 짧은 음표에 자리를 점점 더 줌)
// 리드시트 가사 크기 후보(MEI 단위, 큰 것부터) · 절 사이 줄 높이 배율 (Verovio 기본 1)
const LEAD_LYRICS = [6, 5.5, 5];
const LEAD_VERSE_GAP = 1.25;
const SPREADS = [0.6, 0.5, 0.4, 0.3, 0.2]; // Verovio MEI 단위 = 오선 한 칸의 절반
function pickLyricTop(draw, width) {
  let best = null;
  for (const lt of LYRIC_TOPS) {
    const svgs = draw(lt);
    const n = measureLyrics(svgs, width).tight;
    if (!best || n < best.n) best = { lt, svgs, n };
    if (n === 0) break;
  }
  return best;
}

let lastSvgs = [];
let lastPage = { pageWidth: 2100, pageHeight: 2970 }; // 0.1mm
/**
 * 곡 하나를 배치해 페이지별 SVG로 그린다. view: "score"(원본 줄·페이지) | "large"(크게)
 * 화면 보기(renderScore)와 콘티 PDF(exportSetPdf)가 같이 쓴다
 */
async function layoutSong(song, shift, view) {
  const [tk, xml] = await Promise.all([toolkit(), loadXml(song)]);
  const page = pageLayout(xml);
    const wantSystems = systemCount(xml, page);
    // 성가대 곡·보표 4개 이상 총보: MuseScore처럼 빈 보표도 그대로 두고(줄마다 보표 구성이 같게)
    // 줄 사이를 페이지 높이에 맞춰 벌린다. 단선율·찬송가(2~3보표)는 지금처럼 촘촘하게
    const staves = [...xml.matchAll(/<part\s+id=[\s\S]*?<\/part>/g)]
      .reduce((n, m) => n + +(m[0].match(/<staves>\s*(\d+)/)?.[1] ?? 1), 0);
    const multi = song.category === "choir" || staves >= 4;
    // MuseScore 가사 크기(pt, 오선 크기에 비례: 1.764mm 기준) → Verovio lyricSize(MEI 단위 = 오선 한 칸의 절반)
    //   글자 mm = pt × 0.3528 × (칸/1.764) → ÷ (칸/2) = pt × 0.4
    const filePt = +(xml.match(/<lyric-font[^>]*font-size="([\d.]+)"/)?.[1] ?? 0);
    const fileLyricSize = filePt ? Math.round(filePt * 0.4 * 10) / 10 : 5;
    // 단선율 리드시트(CCM 등 보표 1개): 절이 여러 줄 쌓이므로 가사를 조금 크게, 절 사이(위아래)를 띄워 읽기 쉽게 한다.
    // 원래 배치(줄·페이지)에 안 들어가면 아래에서 한 단계씩 작게 (LEAD_LYRICS)
    const lead = staves === 1;
    const render = ({ breaks, adjustPageHeight = false, spacingLinear = 0.25, spacingNonLinear = 0.6, spacingStaff = 6,
      spacingSystem = 8, lyricSize = multi ? fileLyricSize : lead ? LEAD_LYRICS[0] : 5,
      lyricHeightFactor = lead ? LEAD_VERSE_GAP : 1, lyricTopMinMargin = LYRIC_TOPS[0], layout = page.options,
      justify = multi, groupSpacing = null }) => {
      tk.setOptions({
        ...layout,
        scale: 40, lyricSize, lyricHeightFactor, lyricTopMinMargin, spacingLinear, spacingNonLinear, spacingStaff, spacingSystem,
        minLastJustification: 0.3, // MuseScore 기본값: 마지막 줄이 30% 이상 차면 끝까지 늘림
        // 줄(시스템) 사이는 일정한 간격으로 두고, 페이지 아래를 채우려고 벌리지 않는다 (벌리면 줄 사이가 너무 멀어 보임)
        justifyVertically: justify, justificationMaxVertical: 1, // 남는 공간이 많아도(기본 30%까지만) 페이지 끝까지 채움
        // 괄호·중괄호로 묶인 보표(합창 S/A–T/B, 피아노) 안의 간격도 보표 간격과 같게
        ...(groupSpacing != null ? { spacingBraceGroup: groupSpacing, spacingBracketGroup: groupSpacing } : {}),
        // 총보: 남는 세로 공간은 보표 사이·줄 사이에 같은 몫으로 나눠 넣는다(Verovio 기본 가중치) → 같은 간격끼리는 계속 같게
        condense: multi ? "none" : "auto", systemDivider: "none",
        font: "Leland", // MuseScore 4 기본 악보 글꼴
        breaks, adjustPageHeight,
        header: "auto", footer: "none",
        transpose: transposeOpt(song, shift),
        svgViewBox: true,
      });
      tk.loadData(fixRepeatSigns(fixChordKinds(fixVerseLabels(respellKeyChanges(xml, song, shift)))));
      const svgs = [];
      // 페이지 폭이 좁으면 제목도 그만큼 작게 (작곡자 이름과 겹치지 않도록)
      const titleSize = TITLE_SIZE * Math.min(1, layout.pageWidth / page.options.pageWidth);
      for (let p = 1, n = tk.getPageCount(); p <= n; p++) svgs.push(styleSvg(tk.renderToSVG(p), titleSize));
      return svgs;
    };
    // adjustPageHeight로 그린 페이지가 원래 용지 높이 안에 들어가는지 (viewBox = 0.1mm × scale 40%)
    const fits = (svgs) => svgs.every((s) => {
      const m = s.match(/viewBox="0 0 [\d.]+ ([\d.]+)"/);
      return !m || +m[1] <= page.options.pageHeight * 0.4 + 1;
    });
    let svgs, layoutUsed = page.options;
    if (view === "large") {
      // 크게 보기: 줄·페이지를 Verovio가 자동 배치하고 여백을 줄인다.
      // 화면이 좁으면(휴대폰) 페이지 폭도 그만큼 좁혀서, 한 줄에 마디를 적게 넣고 음표·글자가 화면에서 크게 보이게 한다
      const view = viewWidth();
      // 휴대폰(폭 ~370px)에서 오선 한 칸이 5~6px 정도 되도록 A4 폭의 70%까지만 줄인다
      const ratio = Math.max(0.7, Math.min(1, view / DESKTOP_PAGE_PX));
      const pageWidth = Math.round(page.options.pageWidth * ratio);
      const m = ratio < 0.8 ? 60 : 100; // 0.1mm
      const at = (unit) => ({ ...page.options, unit, pageWidth,
        pageHeight: Math.round(pageWidth * page.options.pageHeight / page.options.pageWidth),
        pageMarginLeft: m, pageMarginRight: m, pageMarginTop: m, pageMarginBottom: m });
      layoutUsed = at(11);
      // 세로: 가사가 위 음표에 붙지 않는 가장 작은 가사 위 여백을 먼저 고른다
      const lyricTopMinMargin = pickLyricTop((lt) => render({ breaks: "auto", layout: at(11), spacingLinear: 0.3, lyricTopMinMargin: lt }), view).lt;
      // 가로: Verovio는 한글 굵은 고딕의 폭을 실제보다 좁게 잡아 가사가 겹칠 수 있다.
      // 음표 간격을 조금씩 넓혀 가며 그려 보고, 화면에서 실제로 가사가 겹치지 않는 가장 좁은 간격을 고른다
      let best = null;
      for (const spacingLinear of [0.3, 0.35, 0.4, 0.45, 0.5]) {
        const s = render({ breaks: "auto", layout: at(11), spacingLinear, lyricTopMinMargin });
        const n = measureLyrics(s, view).overlap;
        if (!best || n < best.n) best = { s, n };
        if (n === 0) break;
      }
      svgs = best.s;
    } else if (multi && wantSystems) {
      // 성가대 총보: 보표·줄 간격은 MuseScore가 MusicXML에 적어 둔 값(staff-distance 등)을 Verovio가 그대로 쓰므로
      // 빈 보표가 있어도 간격이 일정하다. 남는 공간은 justifyVertically로 나눠 페이지를 채운다.
      const lyricTopMinMargin = pickLyricTop((lt) => render({ breaks: "encoded", lyricTopMinMargin: lt, justify: false }), viewWidth()).lt;
      // 총보는 한 장에 보표가 많아 MuseScore 파일의 악보 크기가 작게 잡힌 경우가 많다(예: 오선 한 칸 1.05mm).
      // 원본의 줄 나눔·페이지 나눔(한 줄에 들어갈 마디, 한 페이지에 들어갈 줄)은 그대로 두고,
      // 그 배치가 들어가는 한 가장 크게 그린다. 음표·가사 크기는 같은 비율로 함께 커진다.
      // 크기(unit)를 이분 탐색하며 실제로 그려 확인한다:
      //  - 줄 수가 원본과 같다(한 줄에 안 들어가 줄이 더 나뉘지 않음)
      //  - 페이지마다 용지 높이 안에 들어간다
      //  - 오른쪽 여백 밖으로 넘치는 음표·가사가 없다
      //  - 가사 글자끼리 실제로 겹치는 곳이 원본 크기보다 늘지 않는다 (가사는 브라우저에서 실제 글꼴로 그려 잰다)
      const base = page.options.unit;
      const width = viewWidth();
      const at = (unit) => ({ ...page.options, unit });
      // 마디 안 음표 간격: 고정 몫(spacingLinear)을 줄이면 16분음표가 몰린 마디에 자리가 더 간다.
      // 가사가 실제 글꼴(굵은 고딕)로 겹치지 않는 값을 크기마다 고른다
      const LINEAR = [0.25, 0.2, 0.15, 0.1];
      const trial = (unit, spacingLinear) =>
        render({ layout: at(unit), spacingLinear, lyricTopMinMargin, breaks: "encoded", adjustPageHeight: true, justify: false });
      const good = (unit) => {
        for (const spacingLinear of LINEAR) {
          const s = trial(unit, spacingLinear);
          if (countSystems(s) !== wantSystems || !fits(s)) return null; // 간격을 바꿔도 줄·페이지는 그대로라 더 볼 필요 없음
          if (!overflowsRight(s, width) && measureLyrics(s, width).collide === 0) return { unit, spacingLinear };
        }
        return null;
      };
      let ok = null, lo = base, hi = 12; // Verovio unit 상한 12 (오선 한 칸 2.4mm)
      ok = good(hi);
      if (ok) lo = hi;
      else {
        ok = good(base);
        while (hi - lo > 0.125) {
          const mid = Math.round(((lo + hi) / 2) * 8) / 8;
          const r = good(mid);
          if (r) { lo = mid; ok = r; } else hi = mid;
        }
      }
      layoutUsed = at(ok?.unit ?? base);
      svgs = render({ layout: layoutUsed, spacingLinear: ok?.spacingLinear ?? 0.25, lyricTopMinMargin, breaks: "encoded" });
    } else if (!wantSystems) {
      // 줄 나눔 정보 없는 파일: 전부 자동 배치
      svgs = pickLyricTop((lt) => render({ breaks: "auto", lyricTopMinMargin: lt }), viewWidth()).svgs;
    } else {
      // MuseScore가 정한 줄·페이지 나눔을 그대로 사용(encoded) → 한 줄 마디 수·페이지 수가 MuseScore와 같다.
      // Verovio 간격이 MuseScore보다 조금 넓어 한 줄에 안 들어가거나(줄이 더 나뉨) 페이지 아래로 넘치면 간격을 좁혀 다시 배치
      // 가로(음표 간격) → 세로(줄 사이·오선 사이) → 마지막으로 가사 크기 순으로 조금씩 좁힌다.
      // 가사 위 여백은 먼저 곡마다 고르고(pickLyricTop) 줄이지 않는다 — 좁히면 낮은 음(덧줄) 밑 가사가 음표에 붙어 읽기 어렵다
      // 가사 크기·절 간격 후보: 큰 것부터 그려 보고, 원래 줄·페이지 배치에 들어가면서 옆 가사와 붙는 곳이 없는 첫 후보를 쓴다.
      // 어느 후보도 안 되면 원래 크기(5, 절 간격 기본)로 그린다
      const lyricSets = lead
        ? [...LEAD_LYRICS.map((lyricSize) => ({ lyricSize })), { lyricSize: 5, lyricHeightFactor: 1 }]
        : [{}];
      const tight = { spacingSystem: 4, spacingStaff: 4 };
      const tighter = { spacingSystem: 2, spacingStaff: 2 };
      const width = viewWidth();
      let ok = null, overlap = Infinity, lyricTopMinMargin, lyrics = lyricSets.at(-1);
      for (const [li, ly] of lyricSets.entries()) {
        const last = li === lyricSets.length - 1;
        const lt = pickLyricTop((lt) => render({ ...ly, breaks: "encoded", lyricTopMinMargin: lt }), width).lt;
        const tries = [{}, { spacingLinear: 0.2 }, { spacingSystem: 5 }, tight, { ...tight, spacingLinear: 0.2 },
          { ...tighter, spacingLinear: 0.2 }, { ...tighter, spacingLinear: 0.15 },
          ...(last ? [{ ...tighter, spacingLinear: 0.15, lyricSize: 4.5 }] : [])].map((t) => ({ ...ly, ...t }));
        const fitsEncoded = (t) => {
          const s = render({ ...t, lyricTopMinMargin: lt, breaks: "encoded", adjustPageHeight: true });
          return countSystems(s) === wantSystems && fits(s) ? s : null;
        };
        let found = tries.find(fitsEncoded), n = Infinity;
        if (found) {
          // 가로: 줄마다 마디 수가 정해져 있고 줄은 폭 끝까지 늘어나므로 전체 간격을 넓혀도 소용없다.
          // 대신 줄 안 간격 배분(spacingNonLinear: 작을수록 짧은 음표에도 자리를 더 줌)을 바꿔 가며,
          // 화면에서 실제로 가사가 옆 가사와 붙지 않는 배치를 고른다
          let best = null;
          for (const spacingNonLinear of SPREADS) {
            const t = { ...found, spacingNonLinear };
            const s = fitsEncoded(t);
            if (!s) continue;
            const m = measureLyrics(s, width);
            if (!best || m.overlap < best.n) best = { t, n: m.overlap };
            if (m.overlap === 0) break;
          }
          if (best) ({ t: found, n } = best);
        }
        if (found && (n === 0 || last)) { ok = found; overlap = n; lyricTopMinMargin = lt; lyrics = ly; break; }
        if (last) lyricTopMinMargin = lt;
      }
      // 끝내 안 맞으면 줄 나눔만 지키고 페이지는 자동으로 나눈다
      svgs = ok ? render({ ...ok, lyricTopMinMargin, breaks: "encoded" }) : render({ ...lyrics, ...tighter, spacingLinear: 0.15, lyricSize: 4.5, lyricTopMinMargin, breaks: "line" });
      if (overlap > 0) {
        // 16분음표가 빽빽한 마디가 한 줄에 몰려 있으면 MuseScore 줄 나눔으로는 가사 자리가 모자란다.
        // 그 곡만 Verovio가 줄을 다시 나누게 해서(음표 간격을 넓혀 가며) 가사 겹침이 줄어들면 그 배치를 쓴다.
        // 페이지 수가 늘어나는 배치는 쓰지 않는다
        const pages = svgs.length;
        let n0 = ok ? overlap : measureLyrics(svgs, width).overlap;
        for (const spacingLinear of [0.25, 0.3, 0.35, 0.4]) {
          const s = render({ ...lyrics, lyricTopMinMargin, breaks: "auto", spacingLinear });
          if (s.length > pages) break;
          const n = measureLyrics(s, width).overlap;
          if (n < n0) ({ s: svgs, n: n0 } = { s, n });
          if (n0 === 0) break;
        }
      }
    }
  return { svgs, layout: layoutUsed };
}

async function renderScore() {
  const song = state.current;
  if (!song) return;
  const id = ++state.renderId;
  setBusy("악보 그리는 중…");
  try {
    const { svgs, layout: layoutUsed } = await layoutSong(song, state.shift, state.view);
    if (id !== state.renderId) return;
    lastSvgs = svgs;
    lastPage = layoutUsed;
    lastViewWidth = viewWidth();
    $("pages").innerHTML = lastSvgs.map((svg) => `<div class="page">${svg}</div>`).join("");
  } catch (e) {
    console.error(e);
    $("pages").innerHTML = `<div class="error">악보를 불러오지 못했습니다.\n${esc(String(e.message || e))}</div>`;
    lastSvgs = [];
  } finally {
    if (id === state.renderId) setBusy("");
  }
}

function setView(view, { render = true } = {}) {
  state.view = view === "large" ? "large" : "score";
  store.set("view", state.view);
  for (const b of $("view").children) b.classList.toggle("on", b.dataset.view === state.view);
  if (render && state.current) renderScore();
}

function setShift(shift, { render = true } = {}) {
  state.shift = Math.max(-11, Math.min(11, shift));
  if (state.set === null) store.set("shift:" + state.current.id, state.shift);
  else setItemShift(state.set, state.shift); // 콘티에서 연 곡: 콘티의 조를 바꾼다(수정 권한이 있을 때)
  renderKeys();
  writeHash();
  renderList();
  if (render) renderScore();
}

function openSong(song, shift, setIndex = null) {
  state.current = song;
  state.set = setIndex;
  state.shift = Math.max(-11, Math.min(11, shift ?? savedShift(song.id)));
  if (setIndex === null) store.set("shift:" + song.id, state.shift);
  renderSetNav();
  $("toolbar").hidden = false;
  $("songTitle").textContent = (song.number ? `${song.number}장 ` : "") + song.title;
  $("songSub").textContent = [song.categoryLabel, song.subtitle, song.composer].filter(Boolean).join(" · ");
  $("app").classList.add("viewing");
  document.title = `${song.title} — 악보`;
  renderKeys();
  writeHash();
  renderList();
  $("pages").scrollTop = 0;
  renderScore();
}

/* ───────── 내보내기 ───────── */
// 300dpi 픽셀 크기 (용지 크기는 악보 파일 기준, 0.1mm → inch)
const pxSize = (layout = lastPage) => ({ w: Math.round((layout.pageWidth / 254) * 300), h: Math.round((layout.pageHeight / 254) * 300) });

function svgToCanvas(svg, layout = lastPage) {
  const { w: DPI_W, h: DPI_H } = pxSize(layout);
  return new Promise((resolve, reject) => {
    // 고해상도로 래스터화되도록 크기를 명시
    const sized = svg.replace(/<svg([^>]*?)\swidth="[^"]*"/, "<svg$1").replace(/<svg([^>]*?)\sheight="[^"]*"/, "<svg$1")
      .replace("<svg", `<svg width="${DPI_W}" height="${DPI_H}"`);
    const url = URL.createObjectURL(new Blob([sized], { type: "image/svg+xml;charset=utf-8" }));
    const img = new Image();
    img.onload = () => {
      const c = document.createElement("canvas");
      c.width = DPI_W; c.height = DPI_H;
      const ctx = c.getContext("2d");
      ctx.fillStyle = "#fff"; ctx.fillRect(0, 0, c.width, c.height);
      ctx.drawImage(img, 0, 0, c.width, c.height);
      URL.revokeObjectURL(url);
      resolve(c);
    };
    img.onerror = () => { URL.revokeObjectURL(url); reject(new Error("이미지 변환 실패")); };
    img.src = url;
  });
}

function fileBase() {
  const s = state.current;
  return `${s.number ? s.number + "_" : ""}${s.title}_${keyName(s, state.shift).replace("♯", "#").replace("♭", "b")}`.replace(/[\\/:*?"<>|]/g, "");
}

function download(blob, name) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = name;
  document.body.appendChild(a); a.click(); a.remove();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}

async function exportAs(kind) {
  if (!lastSvgs.length) return;
  const btns = [$("dlPdf"), $("dlPng")];
  btns.forEach((b) => (b.disabled = true));
  setBusy(`${kind.toUpperCase()} 만드는 중…`);
  try {
    const canvases = [];
    for (const svg of lastSvgs) canvases.push(await svgToCanvas(svg));
    if (kind === "pdf") {
      const { jsPDF } = window.jspdf;
      const pw = lastPage.pageWidth / 10, ph = lastPage.pageHeight / 10; // mm
      const pdf = new jsPDF({ unit: "mm", format: [pw, ph], orientation: pw > ph ? "landscape" : "portrait" });
      canvases.forEach((c, i) => {
        if (i) pdf.addPage([pw, ph], pw > ph ? "landscape" : "portrait");
        pdf.addImage(c, "PNG", 0, 0, pw, ph, undefined, "FAST");
      });
      pdf.setProperties({ title: `${state.current.title} (${keyName(state.current, state.shift)})` });
      download(pdf.output("blob"), fileBase() + ".pdf");
    } else {
      // 페이지마다 따로 PNG (여러 장이면 파일명 뒤에 _1, _2 …)
      const n = canvases.length;
      for (const [i, c] of canvases.entries()) {
        const blob = await new Promise((r) => c.toBlob(r, "image/png"));
        download(blob, fileBase() + (n > 1 ? `_${i + 1}` : "") + ".png");
        // 연달아 누르면 브라우저가 뒤 파일을 무시할 수 있어 조금 띄운다
        if (i < n - 1) await new Promise((r) => setTimeout(r, 400));
      }
    }
  } catch (e) {
    console.error(e);
    alert("다운로드 파일을 만들지 못했습니다: " + (e.message || e));
  } finally {
    btns.forEach((b) => (b.disabled = false));
    setBusy("");
  }
}

/* ───────── URL (#song=ccm/생수의강&shift=-2) ───────── */
function writeHash() {
  const p = new URLSearchParams();
  if (state.current && state.set !== null) {
    p.set("set", state.service); p.set("i", state.set + 1);
    return history.replaceState(null, "", "#" + p.toString());
  }
  if (state.current) p.set("song", state.current.id);
  if (state.current && state.shift) p.set("shift", state.shift);
  history.replaceState(null, "", "#" + p.toString());
}
function readHash() {
  const p = new URLSearchParams(location.hash.slice(1));
  if (p.has("set")) { // #set=sunday&i=2 → 그 예배 콘티의 2번째 곡
    const svc = state.services.find((s) => s.id === p.get("set"));
    if (!svc) return;
    if (state.service !== svc.id) { state.service = svc.id; store.set("service", svc.id); }
    state.cat = "set";
    const i = Math.max(0, (parseInt(p.get("i"), 10) || 1) - 1);
    if (svc.items[i] && !(state.set === i && state.current?.id === svc.items[i].song)) openSetItem(i);
    else renderList();
    return;
  }
  const song = state.songs.find((s) => s.id === p.get("song")?.normalize("NFC"));
  const shift = p.has("shift") ? parseInt(p.get("shift"), 10) || 0 : undefined;
  if (song && (song !== state.current || (shift ?? state.shift) !== state.shift)) openSong(song, shift);
}
// 공유받은 링크를 붙여넣거나 뒤로가기 등으로 주소가 바뀐 경우
window.addEventListener("hashchange", readHash);

/* ───────── 예배 콘티 ───────── */
// 수정 비밀번호는 이 기기에 저장해 두고 요청마다 보낸다 (서버 data/password)
const editPw = () => store.get("editPw", "");
const curService = () => state.services.find((s) => s.id === state.service) ?? state.services[0];
const songById = (id) => state.songs.find((s) => s.id === id);

async function loadServices() {
  try {
    const r = await (await fetch("/api/setlists")).json();
    state.services = r.services; state.editable = r.editable;
  } catch { state.services = []; }
  if (!state.services.some((s) => s.id === state.service)) state.service = state.services[0]?.id ?? "sunday";
}

function renderSetList() {
  const ul = $("list");
  const svc = curService();
  if (!svc) { ul.innerHTML = `<li class="none">콘티를 불러오지 못했습니다.</li>`; return; }
  let html = `<li><div class="services">${state.services.map((s) =>
    `<button data-svc="${s.id}" class="${s.id === svc.id ? "on" : ""}">${esc(s.label)} <span>${s.items.length || ""}</span></button>`).join("")}</div></li>`;
  const when = svc.updated ? new Date(svc.updated).toLocaleDateString("ko-KR", { month: "long", day: "numeric", weekday: "short" }) + " 수정" : "";
  html += `<li class="set-head"><div><div class="name">${esc(svc.label)}</div><div class="meta">${svc.items.length}곡${when ? " · " + when : ""}</div></div>
    <div class="set-acts">${svc.items.length ? `<button class="link" data-act="pdf" title="콘티 전체를 저장된 조로 PDF 하나에">PDF</button>` : ""}
    ${state.editable ? `<button class="link" data-act="edit">${state.editing ? "완료" : "편집"}</button>` : ""}</div></li>`;
  if (!svc.items.length) html += `<li class="none">아직 곡이 없습니다.${state.editable ? "<br>편집을 눌러 곡을 추가하세요." : ""}</li>`;
  const n = svc.items.length;
  svc.items.forEach((it, i) => {
    const s = songById(it.song);
    if (!s) { html += `<li class="song" data-i="${i}"><span class="ord">${i + 1}</span><div class="body"><div class="t">(없는 곡: ${esc(it.song)})</div></div>${state.editing ? `<div class="ops"><button data-act="del" data-i="${i}" title="빼기">✕</button></div>` : ""}</li>`; return; }
    const active = state.set === i && state.current?.id === s.id;
    const key = state.editing
      ? `<select class="keysel" data-i="${i}" title="조">${keyChoices(s, it.shift).map(([sh, label]) => `<option value="${sh}"${sh === it.shift ? " selected" : ""}>${label}</option>`).join("")}</select>`
      : `<span class="key${it.shift ? " changed" : ""}" title="${it.shift ? "원조 " + keyName(s) : "원조"}">${keyName(s, it.shift)}</span>`;
    const ops = state.editing ? `<div class="ops">
        <button data-act="up" data-i="${i}" title="위로"${i === 0 ? " disabled" : ""}>▲</button>
        <button data-act="down" data-i="${i}" title="아래로"${i === n - 1 ? " disabled" : ""}>▼</button>
        <button data-act="del" data-i="${i}" title="빼기">✕</button></div>` : "";
    html += `<li class="song${active ? " active" : ""}" data-i="${i}"><span class="ord">${i + 1}</span>
      <div class="body"><div class="t">${s.number ? s.number + "장 " : ""}${esc(s.title)}</div><div class="s">${esc(s.categoryLabel)}</div></div>${key}${ops}</li>`;
  });
  if (state.editing) {
    const q = norm(state.q);
    html += `<li class="add-title">곡 추가 — 위 검색창에서 제목·장 번호·초성으로 찾으세요</li>`;
    addCandidates().forEach((s, k) => {
      html += `<li class="song${k === state.cursor ? " cursor" : ""}" data-add="${esc(s.id)}">
        ${s.category === "hymn" ? `<span class="num">${s.number ?? ""}</span>` : ""}
        <div class="body"><div class="t">${highlight(s.title, q)}</div><div class="s">${esc(s.categoryLabel)}</div></div>
        <span class="key">${keyName(s)}</span><button class="add" data-act="add">추가</button></li>`;
    });
  }
  ul.innerHTML = html;
  ul.querySelector(".cursor")?.scrollIntoView({ block: "nearest" });
}

/** 편집 중 검색 결과 (검색어가 있을 때만, 최대 30곡) */
function addCandidates() {
  const q = norm(state.q);
  if (!q) return [];
  return Object.keys(sorters).flatMap((c) => state.songs.filter((s) => s.category === c && matches(s, q)).sort(sorters[c])).slice(0, 30);
}

/** 조 선택지: 원조 기준 가까운 쪽(-5 ~ +6반음) 12개 */
function keyChoices(song, cur = 0) {
  const out = [];
  for (let sh = -5; sh <= 6; sh++) {
    // 이미 저장된 조가 다른 옥타브 쪽(예: -10 = 낮게)이면 그 값을 그대로 보여 준다
    const v = mod12(sh) === mod12(cur) ? cur : sh;
    out.push([v, keyName(song, v) + (v === 0 ? " (원조)" : v < -5 ? " (낮게)" : v > 6 ? " (높게)" : "")]);
  }
  return out;
}

function openSetItem(i) {
  const it = curService().items[i];
  const s = it && songById(it.song);
  if (!s) return;
  state.cat = "set";
  openSong(s, it.shift, i);
}

function renderSetNav() {
  const inSet = state.set !== null;
  $("setNav").hidden = !inSet;
  $("setKeyNote").hidden = true;
  if (!inSet) return;
  const svc = curService();
  $("setPos").textContent = `${svc.label} ${state.set + 1}/${svc.items.length}`;
  $("prevSong").disabled = state.set === 0;
  $("nextSong").disabled = state.set >= svc.items.length - 1;
}

async function onSetListClick(e) {
  const svcBtn = e.target.closest("[data-svc]");
  if (svcBtn) {
    state.service = svcBtn.dataset.svc; store.set("service", state.service); state.set = null; renderSetNav(); writeHash();
    renderList(); return refreshServices();
  }
  const act = e.target.closest("[data-act]")?.dataset.act;
  if (act === "pdf") return exportSetPdf();
  if (act === "edit") {
    if (state.editing) { state.editing = false; state.q = $("q").value = ""; $("q").placeholder = "제목 · 장 번호 · 초성(ㅅㅅㅇㄱ)"; return renderList(); }
    if (await ensurePassword()) { state.editing = true; $("q").placeholder = "추가할 곡 검색 (제목 · 장 번호 · 초성)"; $("q").focus(); }
    return renderList();
  }
  const li = e.target.closest("li.song"); if (!li) return;
  if (act === "add" || li.dataset.add) return addItem(songById(li.dataset.add));
  const i = +li.dataset.i;
  const items = [...curService().items];
  if (act === "up" || act === "down") {
    const j = act === "up" ? i - 1 : i + 1;
    [items[i], items[j]] = [items[j], items[i]];
    // 보고 있던 곡의 순서도 따라 바꾼다
    if (state.set === i) state.set = j; else if (state.set === j) state.set = i;
    return saveItems(items);
  }
  if (act === "del") {
    if (!confirm(`"${songById(items[i].song)?.title ?? items[i].song}"을(를) 콘티에서 뺄까요?`)) return;
    items.splice(i, 1);
    if (state.set === i) state.set = null; else if (state.set > i) state.set--;
    return saveItems(items);
  }
  if (e.target.closest("select")) return;
  openSetItem(i);
}

async function ensurePassword() {
  if (editPw() && (await checkPassword(editPw()))) return true;
  const pw = prompt("콘티 수정 비밀번호를 입력하세요.");
  if (!pw) return false;
  if (await checkPassword(pw)) { store.set("editPw", pw); return true; }
  alert("비밀번호가 틀렸습니다.");
  return false;
}
async function checkPassword(pw) {
  try { return (await fetch("/api/auth", { method: "POST", headers: { "X-Edit-Password": encodeURIComponent(pw) } })).ok; } catch { return false; }
}

function addItem(song) {
  if (!song) return;
  const items = [...curService().items, { song: song.id, shift: 0 }];
  state.q = $("q").value = ""; state.cursor = -1;
  saveItems(items);
}

/** 콘티 안 곡의 조를 바꾼다. 편집 중일 때만 콘티에 저장하고, 아니면 이번 보기에만 적용 */
function setItemShift(i, shift) {
  const svc = curService();
  if (!svc.items[i]) return;
  if (!state.editing || !editPw()) {
    $("setKeyNote").hidden = svc.items[i].shift === shift;
    $("setKeyNote").textContent = "콘티에는 저장 안 됨 (편집 중에만 저장)";
    return;
  }
  if (svc.items[i].shift === shift) return;
  const items = svc.items.map((it, k) => (k === i ? { ...it, shift } : it));
  if (state.set === i && state.shift !== shift) { state.shift = shift; renderKeys(); renderScore(); }
  saveItems(items);
}

// 저장은 순서대로 하나씩. 각 요청은 그 순간의 목록을 보내고, 앞 요청이 돌려준 rev를 이어 쓴다.
// 하나라도 실패하면 남은 저장은 보내지 않고, 다 끝난 뒤 서버 내용으로 되돌린다
let saving = Promise.resolve(), pendingSaves = 0, saveFailed = null;
function saveItems(items) {
  const svc = curService();
  svc.items = items; // 화면 먼저 바꾸고 서버에 저장
  renderList(); renderSetNav(); writeHash();
  pendingSaves++;
  saving = saving.then(async () => {
    try {
      if (saveFailed) return;
      const r = await fetch(`/api/setlists/${svc.id}`, {
        method: "PUT", headers: { "Content-Type": "application/json", "X-Edit-Password": encodeURIComponent(editPw()) },
        body: JSON.stringify({ items, rev: svc.rev }),
      });
      const body = await r.json().catch(() => ({}));
      if (r.ok) {
        // 뒤에 저장이 더 남아 있으면 화면 목록(더 최신)은 두고 rev만 받는다
        if (pendingSaves > 1) Object.assign(svc, { rev: body.setlist.rev, updated: body.setlist.updated });
        else { Object.assign(svc, body.setlist); renderList(); }
        return;
      }
      if (r.status === 403) { store.set("editPw", ""); state.editing = false; }
      saveFailed = body.error || r.statusText;
    } catch (e) {
      saveFailed = e.message || String(e);
    } finally {
      if (--pendingSaves === 0 && saveFailed) {
        const msg = saveFailed; saveFailed = null;
        await loadServices(); // 다른 사람이 고친 최신 내용으로
        state.set = null; renderSetNav(); renderList();
        alert("저장하지 못했습니다: " + msg);
      }
    }
  });
}

/**
 * 콘티 전체를 PDF 하나로: 곡마다 콘티에 저장된 조로, 원본 보기(MuseScore 줄·페이지)로 그려 순서대로 붙인다.
 * 곡마다 용지 크기가 다르면 그 크기 그대로 페이지를 만든다
 */
let exportingSet = false;
async function exportSetPdf() {
  if (exportingSet) return;
  const svc = curService();
  const items = svc.items.filter((it) => songById(it.song));
  if (!items.length) return;
  exportingSet = true;
  try {
    let pdf = null;
    for (const [k, it] of items.entries()) {
      const song = songById(it.song);
      setBusy(`PDF 만드는 중… (${k + 1}/${items.length}) ${song.title}`);
      const { svgs, layout } = await layoutSong(song, it.shift, "score");
      // 첫 페이지 제목 뒤에 콘티 조를 붙인다: "모든 영광을 하나님께 (A)"
      svgs[0] = svgs[0].replace(/(class="title-big"[^>]*>)([^<]+)/, (_, a, t) => `${a}${t} (${keyName(song, it.shift)})`);
      const pw = layout.pageWidth / 10, ph = layout.pageHeight / 10; // mm
      const orient = pw > ph ? "landscape" : "portrait";
      for (const svg of svgs) {
        const c = await svgToCanvas(svg, layout);
        if (!pdf) pdf = new window.jspdf.jsPDF({ unit: "mm", format: [pw, ph], orientation: orient });
        else pdf.addPage([pw, ph], orient);
        pdf.addImage(c, "PNG", 0, 0, pw, ph, undefined, "FAST");
      }
    }
    const day = new Date().toLocaleDateString("sv-SE"); // YYYY-MM-DD
    pdf.setProperties({ title: `${svc.label} 콘티 ${day}` });
    download(pdf.output("blob"), `${svc.label}_${day}.pdf`);
  } catch (e) {
    console.error(e);
    alert("PDF를 만들지 못했습니다: " + (e.message || e));
  } finally {
    exportingSet = false;
    setBusy("");
  }
}

/** 다른 사람이 고친 콘티를 받아 온다 (예배 탭·예배를 고를 때). 저장 중이면 건너뜀 */
async function refreshServices() {
  if (pendingSaves) return;
  await loadServices();
  if (state.cat === "set") renderList();
  renderSetNav();
}

/* ───────── 이벤트 ───────── */
$("q").addEventListener("input", (e) => { state.q = e.target.value; state.cursor = -1; renderList(); });
$("q").addEventListener("keydown", (e) => {
  const songs = visibleSongs();
  if (e.key === "ArrowDown" || e.key === "ArrowUp") {
    e.preventDefault();
    state.cursor = Math.max(0, Math.min(songs.length - 1, state.cursor + (e.key === "ArrowDown" ? 1 : -1)));
    renderList();
  } else if (e.key === "Enter" && state.cat === "set") {
    const s = state.editing && state.q.trim() ? addCandidates()[Math.max(0, state.cursor)] : null;
    if (s) addItem(s);
  } else if (e.key === "Enter" && songs.length) {
    openSong(songs[Math.max(0, state.cursor)]);
    e.target.blur();
  } else if (e.key === "Escape") {
    e.target.value = state.q = ""; state.cursor = -1; renderList();
  }
});
$("tabs").addEventListener("click", (e) => {
  const b = e.target.closest("button"); if (!b) return;
  state.cat = b.dataset.cat; state.cursor = -1; store.set("cat", state.cat);
  if (state.cat !== "set") { state.editing = false; $("q").placeholder = "제목 · 장 번호 · 초성(ㅅㅅㅇㄱ)"; }
  renderList();
  if (state.cat === "set") refreshServices();
});
$("list").addEventListener("click", (e) => {
  if (state.cat === "set") return onSetListClick(e);
  const li = e.target.closest(".song"); if (!li) return;
  openSong(state.songs.find((s) => s.id === li.dataset.id));
});
$("list").addEventListener("change", (e) => {
  const sel = e.target.closest("select.keysel"); if (!sel) return;
  setItemShift(+sel.dataset.i, +sel.value);
});
$("prevSong").onclick = () => state.set !== null && state.set > 0 && openSetItem(state.set - 1);
$("nextSong").onclick = () => state.set !== null && state.set < curService().items.length - 1 && openSetItem(state.set + 1);
$("keys").addEventListener("click", (e) => {
  const b = e.target.closest("button"); if (!b) return;
  const delta = mod12(+b.dataset.pc - pcOf(state.current.fifths));
  // 같은 방향 선택을 유지: 현재 낮게 보고 있으면 아래쪽, 아니면 가까운 쪽
  let shift = delta > 6 ? delta - 12 : delta;
  if (state.shift < 0 && shift > 0) shift -= 12;
  else if (state.shift > 0 && shift < 0) shift += 12;
  setShift(shift);
});
$("dir").addEventListener("click", (e) => {
  const b = e.target.closest("button"); if (!b || b.disabled) return;
  const want = +b.dataset.dir;
  if (Math.sign(state.shift) !== want) setShift(state.shift - Math.sign(state.shift) * 12);
});
$("up").onclick = () => setShift(state.shift + 1);
$("down").onclick = () => setShift(state.shift - 1);
$("reset").onclick = () => setShift(0);
const setZoom = (z) => { state.zoom = Math.max(0.5, Math.min(2, z)); document.documentElement.style.setProperty("--zoom", state.zoom); store.set("zoom", state.zoom); };
$("zoomIn").onclick = () => setZoom(state.zoom + 0.1);
$("zoomOut").onclick = () => setZoom(state.zoom - 0.1);
$("view").addEventListener("click", (e) => {
  const b = e.target.closest("button"); if (!b) return;
  setView(b.dataset.view);
});
// 크게 보기는 화면 폭에 맞춰 배치하므로, 폭이 크게 바뀌면(화면 회전 등) 다시 그린다
let lastViewWidth = 0, resizeTimer = 0;
window.addEventListener("resize", () => {
  clearTimeout(resizeTimer);
  resizeTimer = setTimeout(() => {
    const w = viewWidth();
    if (state.view === "large" && state.current && Math.abs(w - lastViewWidth) > 40) renderScore();
  }, 300);
});
$("dlPdf").onclick = () => exportAs("pdf");
$("dlPng").onclick = () => exportAs("png");
$("back").onclick = () => { $("app").classList.remove("viewing"); };

document.addEventListener("keydown", (e) => {
  if (e.target.matches("input")) return;
  if (e.key === "/") { e.preventDefault(); $("q").focus(); $("q").select(); }
  if (!state.current) return;
  if (e.key === "ArrowRight") setShift(state.shift + 1);
  if (e.key === "ArrowLeft") setShift(state.shift - 1);
  if (e.key === "[") $("prevSong").click();
  if (e.key === "]") $("nextSong").click();
});

/* ───────── 시작 ───────── */
(async function init() {
  state.cat = store.get("cat", "all");
  state.service = store.get("service", "sunday");
  setZoom(store.get("zoom", 1));
  setView(store.get("view", "score"), { render: false });
  toolkit(); // 미리 로드
  try {
    state.songs = await (await fetch("/api/songs")).json();
  } catch {
    $("list").innerHTML = `<li class="none">곡 목록을 불러오지 못했습니다. 서버(uv run server.py)가 켜져 있는지 확인하세요.</li>`;
    return;
  }
  await loadServices();
  renderList();
  readHash();
})();
