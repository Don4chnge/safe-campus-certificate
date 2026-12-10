// Final presentation deck: Safe Campus Certificate, Team Eduvators
const pptxgen = require("pptxgenjs");
const fs = require("fs");
const { applyTheme } = require("/root/.claude/skills/synced/f12e04c8-df9b-467c-9b2a-167351f58ccc_2d15bd8f-9274-4a68-94f5-435ce748eae9/pptx/scripts/apply_theme.js");
const content = JSON.parse(fs.readFileSync("/home/claude/pres/content.json", "utf8"));
const A = f => "/home/claude/pres/assets/" + f;

const THEME = {
  name: "Safe Campus",
  headFontFace: "Arial",
  bodyFontFace: "Calibri",
  colors: { dk1: "10201C", lt1: "FFFFFF", dk2: "00463C", lt2: "EEF4F1", accent1: "0F8A64", accent2: "D9472F", accent3: "3D6FB6", accent4: "E6F5C8", accent5: "E59A2F", accent6: "5B6B66", hlink: "3D6FB6", folHlink: "6D4C9F" },
};
const H = THEME.colors; // hex values for hex-only options

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5
pres.title = "Safe Campus Certificate";
pres.author = "Team Eduvators";
pres.company = "Eduvos";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;

// ---------- layouts ----------
pres.defineSlideMaster({
  title: "DARK", background: { color: H.dk2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.7, y: 0.9, w: 8.6, h: 2.25, fontSize: 48, bold: true, color: C.background1, valign: "bottom", align: "left", margin: 0 }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "CONTENT", background: { color: H.lt1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.38, w: 10.3, h: 0.95, fontSize: 30, bold: true, color: C.text2, valign: "top", align: "left", margin: 0 }, text: "" } },
    { image: { x: 11.45, y: 6.98, w: 0.95, h: 0.35, path: A("eduvos.png") } },
    { image: { x: 10.55, y: 6.93, w: 0.78, h: 0.375, path: A("nicis_dirisa.png") } },
  ],
  slideNumber: { x: 0.6, y: 7.0, w: 0.6, h: 0.3, fontSize: 10, color: C.accent6, fontFace: "Calibri" },
});

const who = Object.fromEntries(Object.entries(content.team).map(([k, v]) => [k, v.name]));
const S = n => content.slides.find(s => s.n === n);
const SECTIONS = { zwayi: "1. Problem and solution (Zwayi)", unarine: "2. Data and findings (Unarine)", katlego: "3. Machine learning (Katlego)", thabang: "4. Model 3, marshals and demo (Thabang)" };
let lastSection = "";

function newSlide(n, master = "CONTENT") {
  const s = S(n);
  if (SECTIONS[s.who] !== lastSection) { pres.addSection({ title: SECTIONS[s.who] }); lastSection = SECTIONS[s.who]; }
  const slide = pres.addSlide({ masterName: master, sectionTitle: lastSection });
  slide.addText(s.title, { placeholder: "title" });
  const mins = Math.floor(s.secs / 60), secs = s.secs % 60;
  slide.addNotes(`${who[s.who]} (${mins ? mins + " min " : ""}${secs ? secs + " s" : ""}):\n\n${s.say}`);
  if (master === "CONTENT") {
    slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 11.05, y: 0.42, w: 1.7, h: 0.4, fill: { color: C.background2 }, line: { color: C.background2 }, rectRadius: 0.2, objectName: "Speaker chip" });
    slide.addText(who[s.who].split(" ")[0], { x: 11.05, y: 0.42, w: 1.7, h: 0.4, fontSize: 12, bold: true, color: C.text2, align: "center", valign: "middle", margin: 0, isTextBox: true, objectName: "Speaker name" });
  }
  return slide;
}
const T = (slide, text, o) => slide.addText(text, Object.assign({ isTextBox: true, margin: 0, color: C.text1, fontSize: 14, valign: "top" }, o));
const circleIcon = (slide, icon, x, y, d, fill, name) => {
  slide.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill || C.text2 }, line: { color: fill || C.text2 }, objectName: name + " circle" });
  slide.addImage({ path: A(icon), x: x + d * 0.24, y: y + d * 0.24, w: d * 0.52, h: d * 0.52, objectName: name + " icon" });
};
const card = (slide, x, y, w, h, fill, name) => slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill || C.background2 }, line: { color: fill || C.background2 }, rectRadius: 0.12, objectName: name });
const note = (slide, text, y = 6.62) => T(slide, text, { x: 0.6, y, w: 9.7, h: 0.3, fontSize: 10, color: C.accent6, italic: true });
const AX = { catAxisLabelColor: "5B6B66", valAxisLabelColor: "5B6B66", catAxisLabelFontFace: "+mn-lt", valAxisLabelFontFace: "+mn-lt", catAxisLabelFontSize: 12, valAxisLabelFontSize: 11, dataLabelFontFace: "+mn-lt", dataLabelFontSize: 12, dataLabelColor: "10201C", titleFontFace: "+mn-lt", titleFontSize: 13, titleColor: "00463C" };
const grid = () => ({ color: "E3EAE7", size: 0.75 });

// ---------- 1. Title ----------
{
  const sl = newSlide(1, "DARK");
  sl.addImage({ path: A("seal.png"), x: 8.75, y: 0.75, w: 4.0, h: 4.0, objectName: "Certificate seal" });
  T(sl, "Rewarding the campuses where protest stays peaceful", { x: 0.7, y: 3.3, w: 7.6, h: 0.9, fontSize: 24, color: C.accent4 });
  T(sl, [
    { text: "Team Eduvators, Eduvos", options: { bold: true, breakLine: true } },
    { text: "Zwayi Mbokane, Unarine Luvhengo, Katlego Bopape, Thabang Manyama (team lead)", options: { breakLine: true } },
    { text: "DIRISA Student Datathon Challenge 2026: the Sasria challenge" },
  ], { x: 0.7, y: 4.35, w: 7.8, h: 1.1, fontSize: 15, color: C.background1, paraSpaceAfter: 4 });
  card(sl, 0.7, 5.85, 6.4, 1.15, C.background1, "Logo card");
  sl.addImage({ path: A("dirisa_sdc.png"), x: 0.95, y: 5.95, w: 1.4, h: 0.94, objectName: "DIRISA SDC logo" });
  sl.addImage({ path: A("nicis_dirisa.png"), x: 2.75, y: 6.0, w: 1.75, h: 0.84, objectName: "NICIS DIRISA logo" });
  sl.addImage({ path: A("eduvos.png"), x: 4.85, y: 6.05, w: 2.0, h: 0.74, objectName: "Eduvos logo" });
}

// ---------- 2. Problem ----------
{
  const sl = newSlide(2);
  const stats = [["R250m to R500m", "University of Fort Hare, 2025 (first estimate)"], ["R120m", "University of Johannesburg, 2015 to 2016"], ["R15m", "Maluti TVET College fire, 2018"]];
  stats.forEach((s, i) => {
    T(sl, s[0], { x: 0.6, y: 1.65 + i * 1.45, w: 4.6, h: 0.75, fontSize: 40, bold: true, color: C.accent2, fontFace: "Arial" });
    T(sl, s[1], { x: 0.6, y: 2.38 + i * 1.45, w: 4.6, h: 0.4, fontSize: 15, color: C.text1 });
  });
  T(sl, "Sasria, the state insurer for riot damage, pays these claims. Every rand spent on repairs leaves education.", { x: 0.6, y: 6.0, w: 4.8, h: 0.6, fontSize: 14, bold: true, color: C.text2 });
  const real = [["Fort Hare 2025*", 250], ["UJ 2015-16", 120.3], ["UKZN 2015-16", 82], ["NWU 2015-16", 54], ["UWC 2015-16", 46], ["Maluti TVET 2018", 15], ["NMMU 2015-16", 6.6], ["TUT 2015-16", 5.1], ["Zululand 2015-16", 4.5], ["UCT 2016", 3.2]];
  sl.addChart(pres.charts.BAR, [{ name: "Damage (R million)", labels: real.map(r => r[0]), values: real.map(r => r[1]) }], Object.assign({
    x: 5.7, y: 1.45, w: 7.0, h: 5.0, barDir: "bar", catAxisOrientation: "maxMin", chartColors: [H.accent2], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "R#,##0.0\"m\"",
    showTitle: true, title: "Recorded protest damage, rand million (real figures)", valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, barGapWidthPct: 45, objectName: "Real damage chart",
  }, AX));
  note(sl, "* Preliminary estimate R250m to R500m, shown at R250m. Sources: news reports and official statements in our damage dataset, one link per figure.");
}

// ---------- 3. Question and goals ----------
{
  const sl = newSlide(3);
  card(sl, 0.6, 1.5, 12.15, 1.15, C.text2, "Question card");
  T(sl, "How do Sasria, students, SRCs and university management work together to cut property damage during protests, without undermining the right to peaceful protest?", { x: 0.9, y: 1.62, w: 11.6, h: 0.9, fontSize: 19, color: C.background1, valign: "middle", italic: true });
  const goals = [
    ["1", "Find what turns a protest into damage", "Brief objective 1, compulsory: causes and patterns", "Unarine's findings, Models 2 and 3"],
    ["2", "Design a plan where all four groups win", "Brief objective 2, compulsory: stakeholder collaboration", "The Safe Campus Certificate and group rebate"],
    ["3", "Prevent escalation in practice", "Brief objective 3, chosen: prevention", "The five measures and the marshal programme"],
    ["4", "Teach students what damage costs", "Brief objective 4, chosen: education", "Cost talks at registration and the who-pays tool"],
  ];
  goals.forEach((g, i) => {
    const x = 0.6 + (i % 2) * 6.15, y = 2.95 + Math.floor(i / 2) * 1.75;
    card(sl, x, y, 6.0, 1.55, C.background2, "Goal " + g[0]);
    sl.addShape(pres.shapes.OVAL, { x: x + 0.25, y: y + 0.3, w: 0.8, h: 0.8, fill: { color: C.accent1 }, line: { color: C.accent1 }, objectName: "Goal number " + g[0] });
    T(sl, g[0], { x: x + 0.25, y: y + 0.3, w: 0.8, h: 0.8, fontSize: 26, bold: true, color: C.background1, align: "center", valign: "middle", fontFace: "Arial" });
    T(sl, g[1], { x: x + 1.3, y: y + 0.2, w: 4.5, h: 0.45, fontSize: 18, bold: true, color: C.text2 });
    T(sl, g[2], { x: x + 1.3, y: y + 0.68, w: 4.5, h: 0.32, fontSize: 12, color: C.accent6 });
    T(sl, "Where we answer it: " + g[3], { x: x + 1.3, y: y + 1.0, w: 4.55, h: 0.45, fontSize: 13, color: C.text1 });
  });
}

// ---------- 4. Solution ----------
{
  const sl = newSlide(4);
  T(sl, "A campus earns the certificate with five measures", { x: 0.6, y: 1.38, w: 9, h: 0.4, fontSize: 16, bold: true, color: C.accent6 });
  const ms = [["FaRegClock_E6F5C8.png", "Answer complaints within 14 days"], ["FaHandshake_E6F5C8.png", "Offer mediation before protests"], ["FaRegCalendarAlt_E6F5C8.png", "Publish NSFAS and fee payment dates"], ["FaUserShield_E6F5C8.png", "Fair SRC elections, named march leaders, trained marshals"], ["FaBullhorn_E6F5C8.png", "Talk about the cost of damage at registration"]];
  ms.forEach((m, i) => {
    const x = 0.6 + i * 2.45;
    circleIcon(sl, m[0], x + 0.62, 1.9, 1.0, i === 3 ? C.accent1 : C.text2, "Measure " + (i + 1));
    T(sl, m[1], { x, y: 3.0, w: 2.25, h: 0.8, fontSize: 14, bold: i === 3, color: C.text1, align: "center" });
  });
  const gains = [["Sasria", ["Pays fewer claims", "About 14% net saving after the rebate (simulated data)", "A clear meaning for its own policy words"]], ["The campus", ["Full cover with no excess", "Faster claim payments", "A share of the group rebate"]], ["Students", ["Rebate goes to a fund the SRC and management run together", "A peaceful protest never counts against the campus", "SRC co-signs, plus a twice-yearly free-to-protest survey"]]];
  gains.forEach((g, i) => {
    const x = 0.6 + i * 4.1;
    card(sl, x, 4.1, 3.95, 2.35, i === 0 ? C.text2 : C.background2, "Gain " + g[0]);
    T(sl, g[0], { x: x + 0.25, y: 4.22, w: 3.5, h: 0.45, fontSize: 19, bold: true, color: i === 0 ? C.accent4 : C.text2 });
    T(sl, g[1].map((t, k) => ({ text: t, options: { bullet: true, breakLine: k < g[1].length - 1 } })), { x: x + 0.25, y: 4.7, w: 3.5, h: 1.65, fontSize: 14, color: i === 0 ? C.background1 : C.text1, paraSpaceAfter: 4 });
  });
}

// ---------- 5. Data ----------
{
  const sl = newSlide(5);
  const ds = [
    ["FaNewspaper_00463C.png", "855", "ISS protest reports, 2013 to 2014", "Real. Labelled violent or peaceful. Trains Model 1.", true],
    ["FaFlag_00463C.png", "47", "Student protests, 2015 to 2026", "Real. Coded by our team from news and official statements, one source link each.", true],
    ["FaRegCalendarCheck_00463C.png", "5", "NSFAS payment notices, 2026", "Real. NSFAS, government and media statements.", true],
    ["FaMoneyBillWave_00463C.png", "45", "Cost and funding figures", "Real. DHET, NSFAS, Sasria, universities and Parliament.", true],
    ["FaDatabase_00463C.png", "5 files", "Sasria challenge datasets", "Simulated by the organisers: 150,000 grievances, 25,000 incidents, 30,000 claim lines, 100,000 survey answers, 21,600 operations rows. Patterns only.", false],
  ];
  ds.forEach((d, i) => {
    const x = 0.6 + (i % 3) * 4.1, y = 1.5 + Math.floor(i / 3) * 2.55, w = i < 3 ? 3.95 : (i === 3 ? 3.95 : 8.05);
    card(sl, x, y, w, 2.35, d[4] ? C.background2 : "FFF1EE", "Dataset " + (i + 1));
    sl.addImage({ path: A(d[0]), x: x + 0.25, y: y + 0.25, w: 0.5, h: 0.5, objectName: "Dataset icon " + (i + 1) });
    T(sl, d[1], { x: x + 0.95, y: y + 0.15, w: 2.6, h: 0.7, fontSize: 34, bold: true, color: d[4] ? C.text2 : C.accent2, fontFace: "Arial" });
    T(sl, d[2], { x: x + 0.25, y: y + 0.95, w: w - 0.5, h: 0.4, fontSize: 16, bold: true, color: C.text1 });
    T(sl, d[3], { x: x + 0.25, y: y + 1.38, w: w - 0.5, h: 0.85, fontSize: 13, color: C.accent6 });
  });
}

// ---------- 6. Method ----------
{
  const sl = newSlide(6);
  const steps = [["FaBroom_E6F5C8.png", "Clean", ["Mixed separators and three date formats fixed", "Money stored as text turned into numbers", "Planted typos fixed, repeated rows removed", "Impossible negative amounts set to blank", "ISS: 21 duplicate or contradictory rows removed, each logged"]],
    ["FaSearch_E6F5C8.png", "Explore", ["10 questions on the real events", "7 questions on the Sasria data", "Every chart from Sasria data marked simulated"]],
    ["FaProjectDiagram_E6F5C8.png", "Model", ["Three models, each with one job", "Every model tested on data it never saw", "Honest results kept, even the weak one"]]];
  steps.forEach((s, i) => {
    const x = 0.6 + i * 4.15;
    card(sl, x, 1.55, 3.95, 4.85, C.background2, "Step " + s[1]);
    circleIcon(sl, s[0], x + 0.3, 1.8, 0.95, C.text2, "Step " + s[1]);
    T(sl, (i + 1) + ". " + s[1], { x: x + 1.45, y: 2.0, w: 2.3, h: 0.55, fontSize: 24, bold: true, color: C.text2, fontFace: "Arial" });
    T(sl, s[2].map((t, k) => ({ text: t, options: { bullet: true, breakLine: k < s[2].length - 1 } })), { x: x + 0.3, y: 3.0, w: 3.4, h: 3.2, fontSize: 15, color: C.text1, paraSpaceAfter: 8 });
    if (i < 2) sl.addShape(pres.shapes.RIGHT_ARROW, { x: x + 3.97, y: 3.75, w: 0.16, h: 0.45, fill: { color: C.accent1 }, line: { color: C.accent1 }, objectName: "Arrow " + (i + 1) });
  });
}

// ---------- 7. Money calendar ----------
{
  const sl = newSlide(7);
  const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  const cnt = [0, 17, 3, 3, 4, 3, 2, 5, 4, 5, 1, 0];
  sl.addChart(pres.charts.BAR, [
    { name: "February", labels: months, values: cnt.map((v, i) => i === 1 ? v : 0) },
    { name: "Other months", labels: months, values: cnt.map((v, i) => i === 1 ? 0 : v) },
  ], Object.assign({ x: 0.6, y: 1.45, w: 7.4, h: 5.0, barDir: "col", barGrouping: "stacked", chartColors: [H.accent2, "9FB8D9"], showTitle: true, title: "Real student protests by month they started, 2015 to 2026 (n = 47)", showLegend: false, valGridLine: grid(), catGridLine: { style: "none" }, barGapWidthPct: 40, valAxisMaxVal: 18, valAxisMajorUnit: 3, objectName: "Protests by month chart" }, AX));
  T(sl, "17 of 47 in February", { x: 2.0, y: 2.05, w: 3.0, h: 0.4, fontSize: 15, bold: true, color: C.accent2 });
  const st = [["4x", "the chance of a damaging protest during registration compared with recess"], ["5x", "damaging protests at campuses with the longest funding delays compared with the shortest"]];
  st.forEach((s, i) => {
    card(sl, 8.4, 1.55 + i * 2.2, 4.35, 2.0, C.background2, "Stat " + (i + 1));
    T(sl, s[0], { x: 8.7, y: 1.7 + i * 2.2, w: 3.8, h: 0.85, fontSize: 48, bold: true, color: C.accent2, fontFace: "Arial" });
    T(sl, s[1], { x: 8.7, y: 2.55 + i * 2.2, w: 3.8, h: 0.85, fontSize: 14, color: C.text1 });
  });
  T(sl, "So prevention starts in January.", { x: 8.4, y: 5.95, w: 4.35, h: 0.4, fontSize: 16, bold: true, color: C.text2 });
  note(sl, "Left: real events. Right: Sasria data, simulated by the organisers, patterns only.");
}

// ---------- 8. Silence ----------
{
  const sl = newSlide(8);
  const common = { barDir: "bar", catAxisOrientation: "maxMin", showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0\"%\"", valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, barGapWidthPct: 40, valAxisMaxVal: 36, valAxisMinVal: 0, showTitle: true };
  sl.addChart(pres.charts.BAR, [{ name: "Damage %", labels: ["Never", "Once", "Twice", "3 to 4 times", "5 or more"], values: [14, 18, 21, 24, 30] }],
    Object.assign({ x: 0.6, y: 1.45, w: 6.0, h: 4.2, chartColors: ["E59A2F", "E59A2F", "E59A2F", "E59A2F", H.accent2], invertedColors: [H.accent2], title: "Times students repeated a complaint before the protest: share of protests with property damage", objectName: "Repeat complaints chart" }, common, AX));
  sl.addChart(pres.charts.BAR, [{ name: "Damage %", labels: ["No engagement", "Engagement only", "Engagement plus mediation"], values: [26, 18, 13] }],
    Object.assign({ x: 6.85, y: 1.45, w: 5.9, h: 4.2, chartColors: [H.accent1], title: "Did management talk to students before the protest? Share with property damage", objectName: "Engagement chart" }, common, AX));
  card(sl, 0.6, 5.8, 12.15, 0.7, C.background2, "Takeaway");
  T(sl, "Talking first halves the risk. The type of complaint barely matters: funding, housing and food all sit near 20%. What matters is whether someone answers.", { x: 0.85, y: 5.86, w: 11.7, h: 0.6, fontSize: 15, bold: true, color: C.text2, valign: "middle" });
  note(sl, "Sasria data, simulated by the organisers, patterns only.", 6.62);
}

// ---------- 9. Leadership ----------
{
  const sl = newSlide(9);
  sl.addChart(pres.charts.BAR, [{ name: "Damage or arson %", labels: ["Named leader: SRC or known student organisation (22)", "Unclear, disputed or unaffiliated leadership (25)"], values: [18, 40] }], Object.assign({
    x: 0.6, y: 1.45, w: 7.6, h: 3.6, barDir: "bar", catAxisOrientation: "maxMin", chartColors: [H.accent1], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0\"%\"", valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, barGapWidthPct: 35, valAxisMaxVal: 48, valAxisMinVal: 0,
    showTitle: true, title: "Real student protests reaching property damage or arson, by who led them", objectName: "Leadership chart",
  }, AX));
  T(sl, [{ text: "4 of 22", options: { bold: true, color: C.accent1 } }, { text: " protests with a named leader reached damage or arson. ", options: {} }, { text: "10 of 25", options: { bold: true, color: C.accent2 } }, { text: " did when nobody clearly led.", options: {} }], { x: 0.6, y: 5.2, w: 7.6, h: 0.7, fontSize: 15, color: C.text1 });
  card(sl, 8.6, 1.55, 4.15, 2.15, C.background2, "Leadership fights stat");
  T(sl, "3 of 3", { x: 8.9, y: 1.7, w: 3.6, h: 0.8, fontSize: 44, bold: true, color: C.accent2, fontFace: "Arial" });
  T(sl, "protests sparked by a leadership or governance fight reached damage or arson", { x: 8.9, y: 2.55, w: 3.6, h: 0.9, fontSize: 14, color: C.text1 });
  card(sl, 8.6, 3.95, 4.15, 2.0, C.text2, "Measure link");
  circleIcon(sl, "FaUserShield_E6F5C8.png", 8.85, 4.2, 0.75, C.accent1, "Marshal");
  T(sl, "Points to measure 4: named march leaders and trained marshals", { x: 9.75, y: 4.15, w: 2.85, h: 1.6, fontSize: 15, bold: true, color: C.background1, valign: "middle" });
  note(sl, "Real events coded by our team, one source link each. 47 protests is a small sample: a signal, not proof.");
}

// ---------- 10. Three models ----------
{
  const sl = newSlide(10);
  const m = [["FaFileAlt_E6F5C8.png", "Model 1", "Report reader", "81%", "right on 171 unseen reports", "Tells violent from peaceful, so a peaceful protest never counts against a campus", C.accent1],
    ["FaDice_E6F5C8.png", "Model 2", "Escalation checker", "0.56", "AUC: close to a coin toss", "Tested whether violence is predictable. It is not, so we reward prevention", C.accent6],
    ["FaCalculator_E6F5C8.png", "Model 3", "Damage calculator", "R14.0m", "average error, best of six", "Sets a fair expected-damage target for every campus. The certificate runs on it", C.accent1]];
  m.forEach((d, i) => {
    const x = 0.6 + i * 4.1;
    card(sl, x, 1.5, 3.95, 4.95, C.background2, d[1]);
    circleIcon(sl, d[0], x + 0.3, 1.8, 0.9, C.text2, d[1]);
    T(sl, d[1], { x: x + 1.4, y: 1.85, w: 2.4, h: 0.4, fontSize: 14, color: C.accent6, bold: true });
    T(sl, d[2], { x: x + 1.4, y: 2.2, w: 2.4, h: 0.5, fontSize: 20, bold: true, color: C.text2 });
    T(sl, d[3], { x: x + 0.3, y: 3.0, w: 3.4, h: 1.0, fontSize: 54, bold: true, color: d[6], fontFace: "Arial" });
    T(sl, d[4], { x: x + 0.3, y: 4.0, w: 3.4, h: 0.4, fontSize: 14, color: C.accent6 });
    T(sl, d[5], { x: x + 0.3, y: 4.6, w: 3.4, h: 1.5, fontSize: 15, color: C.text1 });
  });
}

// ---------- 11. Model 1 ----------
{
  const sl = newSlide(11);
  const hdr = { bold: true, color: H.dk2, fill: { color: H.lt2 }, fontSize: 13, align: "center" };
  sl.addTable([
    [{ text: "171 unseen reports", options: hdr }, { text: "Model says peaceful", options: hdr }, { text: "Model says violent", options: hdr }],
    [{ text: "Really peaceful", options: hdr }, { text: "79", options: { fontSize: 24, bold: true, color: H.lt1, fill: { color: H.accent1 }, align: "center" } }, { text: "15", options: { fontSize: 24, color: H.dk1, fill: { color: "FBE3DE" }, align: "center" } }],
    [{ text: "Really violent", options: hdr }, { text: "17", options: { fontSize: 24, color: H.dk1, fill: { color: "FBE3DE" }, align: "center" } }, { text: "60", options: { fontSize: 24, bold: true, color: H.lt1, fill: { color: H.accent1 }, align: "center" } }],
  ], { x: 0.6, y: 1.55, w: 5.6, colW: [1.8, 1.9, 1.9], rowH: [0.5, 0.75, 0.75], valign: "middle", border: { type: "solid", pt: 1, color: H.lt1 }, fontFace: "Calibri", objectName: "Confusion table" });
  const st = [["81%", "correct, against 55% for always guessing peaceful"], ["0.88", "AUC: 0.5 means guessing, 1 means perfect"]];
  st.forEach((s, i) => {
    T(sl, s[0], { x: 0.6 + i * 2.85, y: 3.85, w: 2.7, h: 0.8, fontSize: 44, bold: true, color: C.accent1, fontFace: "Arial" });
    T(sl, s[1], { x: 0.6 + i * 2.85, y: 4.65, w: 2.6, h: 0.75, fontSize: 13, color: C.text1 });
  });
  T(sl, "Words go in as TF-IDF numbers, a logistic regression decides. Sasria uses it to sort incident reports: a person makes the final call.", { x: 0.6, y: 5.55, w: 5.6, h: 0.85, fontSize: 14, color: C.text2, bold: true });
  const words = [["residents", 1.98], ["tyres", 1.44], ["burning", 1.28], ["arrested", 1.21], ["police", 1.03], ["memorandum", -0.86], ["strike", -1.04], ["marched", -1.26], ["march", -1.35]];
  sl.addChart(pres.charts.BAR, [
    { name: "Towards violent", labels: words.map(w => w[0]), values: words.map(w => w[1] > 0 ? w[1] : 0) },
    { name: "Towards peaceful", labels: words.map(w => w[0]), values: words.map(w => w[1] < 0 ? w[1] : 0) },
  ], Object.assign({ x: 6.6, y: 1.45, w: 6.15, h: 5.0, barDir: "bar", barGrouping: "stacked", catAxisOrientation: "maxMin", chartColors: [H.accent2, H.accent3], showTitle: true, title: "Words the model learned: weight towards violent (red) or peaceful (blue)", showLegend: false, valGridLine: grid(), catGridLine: { style: "none" }, barGapWidthPct: 35, valAxisLabelFormatCode: "0.0", catAxisLabelPos: "low", objectName: "Word weights chart" }, AX));
}

// ---------- 12. Model 2 ----------
{
  const sl = newSlide(12);
  card(sl, 0.6, 1.5, 5.3, 4.95, C.background2, "Model 2 result");
  T(sl, "0.56", { x: 0.9, y: 1.7, w: 4.7, h: 1.2, fontSize: 80, bold: true, color: C.accent6, fontFace: "Arial" });
  T(sl, "AUC with one protest left out at a time. 0.5 means a coin toss.", { x: 0.9, y: 2.95, w: 4.7, h: 0.7, fontSize: 15, color: C.text1 });
  T(sl, "41%", { x: 0.9, y: 3.75, w: 4.7, h: 0.85, fontSize: 44, bold: true, color: C.accent6, fontFace: "Arial" });
  T(sl, "of 1,000 shuffled answer sets did as well as the model. Luck matches it.", { x: 0.9, y: 4.6, w: 4.7, h: 0.7, fontSize: 15, color: C.text1 });
  T(sl, "47 real protests, 14 with damage or arson. Regularised logistic regression, 5 features.", { x: 0.9, y: 5.45, w: 4.7, h: 0.8, fontSize: 13, color: C.accent6 });
  sl.addChart(pres.charts.BAR, [{ name: "Damage or arson %", labels: ["Leadership or governance fight (3)", "Cause not reported (6)", "Living conditions or safety (7)", "Fee, debt or registration rules (16)", "NSFAS payment or funding failure (15)"], values: [100, 50, 29, 25, 13] }], Object.assign({
    x: 6.2, y: 1.45, w: 6.55, h: 3.35, barDir: "bar", catAxisOrientation: "maxMin", chartColors: ["9FB8D9"], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0\"%\"", valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, barGapWidthPct: 35, valAxisMaxVal: 120, valAxisMinVal: 0,
    showTitle: true, title: "Real protests reaching damage or arson, by trigger (count in brackets)", objectName: "Damage by trigger chart",
  }, AX));
  card(sl, 6.2, 5.0, 6.55, 1.45, C.text2, "Insight card");
  T(sl, "So we stopped trying to predict strikes. We reward prevention instead.", { x: 6.5, y: 5.05, w: 6.0, h: 1.35, fontSize: 20, bold: true, color: C.background1, valign: "middle" });
}

// ---------- 13. Model 3 ----------
{
  const sl = newSlide(13);
  sl.addChart(pres.charts.BAR, [{ name: "Average error", labels: ["Next year = last year", "Campus 3-year average", "Tweedie GLM", "Random forest", "Gradient boosting", "Two-part GLM (ours)"], values: [19.2, 16.5, 15.4, 14.8, 14.6, 14.0] }], Object.assign({
    x: 0.6, y: 1.45, w: 6.3, h: 4.1, barDir: "bar", catAxisOrientation: "maxMin", chartColors: ["9FB8D9", "9FB8D9", "9FB8D9", "9FB8D9", "9FB8D9", H.dk2], invertedColors: ["9FB8D9"], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "R0.0\"m\"", valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, barGapWidthPct: 35, valAxisMinVal: 0, valAxisMaxVal: 23,
    showTitle: true, title: "Average error per campus-year on 4 locked test years (shorter is better)", objectName: "Model comparison chart",
  }, AX));
  sl.addChart(pres.charts.BAR, [{ name: "% of expected", labels: ["Low engagement", "Middle", "High engagement"], values: [124, 96, 82] }], Object.assign({
    x: 7.2, y: 1.45, w: 5.55, h: 4.1, barDir: "col", chartColors: [H.accent2, "9FB8D9", H.accent1], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0\"%\"", valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, barGapWidthPct: 45, valAxisMinVal: 0, valAxisMaxVal: 145,
    showTitle: true, title: "Actual damage as a share of expected, by engagement before protests", objectName: "Engagement check chart",
  }, AX));
  card(sl, 0.6, 5.7, 12.15, 0.75, C.background2, "How Model 3 works");
  T(sl, "How often (Poisson) x how big (Gamma) = expected damage. It uses only what a campus cannot control: students, funding delays, poverty, building value.", { x: 0.85, y: 5.75, w: 11.7, h: 0.65, fontSize: 14, bold: true, color: C.text2, valign: "middle" });
  note(sl, "Sasria data, simulated by the organisers, patterns only. Trained on 2012/13 to 2021/22, tested on 2022/23 to 2025/26.");
}

// ---------- 14. Group ----------
{
  const sl = newSlide(14);
  sl.addChart(pres.charts.BAR, [{ name: "Chance luck alone shows an 18% drop", labels: ["1", "5", "10", "20", "40", "80", "120"], values: [56, 36, 27, 18, 9, 3, 1] }], Object.assign({
    x: 0.6, y: 1.45, w: 6.6, h: 4.95, barDir: "col", chartColors: ["9FB8D9", "9FB8D9", "9FB8D9", "9FB8D9", H.dk2, "9FB8D9", "9FB8D9"], invertedColors: ["9FB8D9"], showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0\"%\"", valAxisHidden: true, valGridLine: { style: "none" }, catGridLine: { style: "none" }, showLegend: false, barGapWidthPct: 40, valAxisMinVal: 0, valAxisMaxVal: 65,
    showTitle: true, title: "Chance luck alone shows an 18% drop, by number of campuses judged together", showCatAxisTitle: true, catAxisTitle: "Campuses judged together", catAxisTitleFontSize: 12, catAxisTitleColor: "5B6B66", objectName: "Luck by group chart",
  }, AX));
  const st = [["64%", "of expected damage at the 40 most engaged campuses", C.accent1], ["132%", "at the other 80 campuses", C.accent2], ["R790m", "damage the group avoided", C.text2], ["R198m", "25% rebate to SRC and management funds", C.text2]];
  st.forEach((s, i) => {
    const x = 7.55 + (i % 2) * 2.62, y = 1.55 + Math.floor(i / 2) * 2.0;
    card(sl, x, y, 2.5, 1.85, C.background2, "Group stat " + (i + 1));
    T(sl, s[0], { x: x + 0.2, y: y + 0.15, w: 2.2, h: 0.75, fontSize: 34, bold: true, color: s[2], fontFace: "Arial" });
    T(sl, s[1], { x: x + 0.2, y: y + 0.92, w: 2.15, h: 0.85, fontSize: 13, color: C.text1 });
  });
  card(sl, 7.55, 5.6, 5.2, 0.85, C.text2, "Net saving card");
  T(sl, "Sasria's net saving after the rebate: about 14%", { x: 7.8, y: 5.62, w: 4.8, h: 0.8, fontSize: 17, bold: true, color: C.background1, valign: "middle" });
  note(sl, "Sasria data, simulated by the organisers. Demo pool: the 40 campuses with the most engagement, standing in for certified campuses.");
}

// ---------- 15. Why marshals ----------
{
  const sl = newSlide(15);
  T(sl, "What the Regulation of Gatherings Act already says", { x: 0.6, y: 1.45, w: 7.3, h: 0.4, fontSize: 17, bold: true, color: C.accent6 });
  const law = content.marshal_law;
  law.forEach((l, i) => {
    const y = 1.95 + i * 1.12;
    card(sl, 0.6, y, 7.3, 1.0, i === 3 ? "FFF1EE" : C.background2, "Law " + (i + 1));
    sl.addImage({ path: A("FaBalanceScale_00463C.png"), x: 0.8, y: y + 0.27, w: 0.45, h: 0.45, objectName: "Law icon " + (i + 1) });
    T(sl, l[0], { x: 1.45, y: y + 0.1, w: 6.3, h: 0.3, fontSize: 13, bold: true, color: i === 3 ? C.accent2 : C.text2 });
    T(sl, l[1], { x: 1.45, y: y + 0.4, w: 6.3, h: 0.58, fontSize: 13, color: C.text1 });
  });
  card(sl, 8.25, 1.55, 4.5, 4.9, C.text2, "Data card");
  T(sl, "Our real data agrees", { x: 8.55, y: 1.75, w: 3.9, h: 0.4, fontSize: 17, bold: true, color: C.accent4 });
  T(sl, "18%", { x: 8.55, y: 2.25, w: 1.9, h: 0.9, fontSize: 48, bold: true, color: C.accent4, fontFace: "Arial" });
  T(sl, "damage or arson with a named leader", { x: 8.55, y: 3.15, w: 1.9, h: 0.9, fontSize: 13, color: C.background1 });
  T(sl, "40%", { x: 10.6, y: 2.25, w: 1.9, h: 0.9, fontSize: 48, bold: true, color: "F59A87", fontFace: "Arial" });
  T(sl, "with unclear or disputed leadership", { x: 10.6, y: 3.15, w: 1.9, h: 0.9, fontSize: 13, color: C.background1 });
  T(sl, "Trained marshals help an SRC show it took all reasonable steps. That protects students and the SRC from liability for damage.", { x: 8.55, y: 4.35, w: 3.95, h: 1.9, fontSize: 15, bold: true, color: C.background1 });
  note(sl, "Sources: Regulation of Gatherings Act 205 of 1993, sections 3, 8 and 11. SATAWU v Garvas, Constitutional Court, 2012. Real events: 47 protests, small sample.");
}

// ---------- 16. Marshal programme ----------
{
  const sl = newSlide(16);
  const top = [["FaUsers_00463C.png", "1 per 10", "marchers, plus a chief marshal. The SRC picks them. Names go in the notice."],
    ["FaRegCalendarCheck_00463C.png", "January", "one-day course before registration. Half-day refresher in July."],
    ["FaHandHoldingUsd_00463C.png", "Sasria pays", "as part of the certificate. One Maluti-size fire costs about R15m."]];
  top.forEach((t, i) => {
    const x = 0.6 + i * 4.1;
    card(sl, x, 1.45, 3.95, 1.6, C.background2, "Programme fact " + (i + 1));
    sl.addImage({ path: A(t[0]), x: x + 0.25, y: 1.65, w: 0.55, h: 0.55, objectName: "Fact icon " + (i + 1) });
    T(sl, t[1], { x: x + 0.95, y: 1.58, w: 2.9, h: 0.65, fontSize: 28, bold: true, color: C.text2, fontFace: "Arial" });
    T(sl, t[2], { x: x + 0.25, y: 2.28, w: 3.5, h: 0.72, fontSize: 13, color: C.text1 });
  });
  T(sl, "What every marshal learns in one day", { x: 0.6, y: 3.25, w: 8, h: 0.4, fontSize: 17, bold: true, color: C.accent6 });
  const mods = [["FaGavel_E6F5C8.png", "Rights and the law"], ["FaRoute_E6F5C8.png", "The route and the notice"], ["FaComments_E6F5C8.png", "Calm talk to bring tempers down"], ["FaDoorOpen_E6F5C8.png", "Doors and emergency routes open, no weapons, nobody forced"], ["FaFirstAid_E6F5C8.png", "First aid and emergency numbers"], ["FaBroadcastTower_E6F5C8.png", "One contact point with security and police, then a debrief"]];
  mods.forEach((m, i) => {
    const x = 0.6 + i * 2.05;
    circleIcon(sl, m[0], x + 0.55, 3.75, 0.85, i === 2 ? C.accent1 : C.text2, "Module " + (i + 1));
    T(sl, m[1], { x, y: 4.7, w: 1.95, h: 0.95, fontSize: 13, color: C.text1, align: "center" });
  });
  card(sl, 0.6, 5.75, 12.15, 0.75, C.text2, "Checks card");
  T(sl, "Sasria checks: marshal register, copy of the notice, a debrief after each march, a survey question, and a new marshals-present field in incident records.", { x: 0.85, y: 5.78, w: 11.7, h: 0.7, fontSize: 14, bold: true, color: C.background1, valign: "middle" });
  note(sl, "Our proposal. Trainers: campus protection services with an independent conflict-resolution trainer, course co-designed with the SRC. Ratio as reported in a South African protest guide.");
}

// ---------- 17. Demo ----------
{
  const sl = newSlide(17);
  sl.addImage({ path: A("demo_campus.png"), x: 0.6, y: 1.45, w: 7.6, h: 7.6 * 760 / 1280, objectName: "Demo screenshot" });
  const steps = [["Tab 2: Check a campus", "UJ Soweto: expected R129m, actual R32m, below the luck band. The stamp appears."], ["Tab 3: Group rebate", "Move the slider from 25% to 40%. The rebate grows, Sasria keeps most of the saving."], ["Tab 4: Freedom check", "Paste a peaceful report. About 29% chance of violence. It never counts against the campus."]];
  steps.forEach((s, i) => {
    const y = 1.5 + i * 1.6;
    sl.addShape(pres.shapes.OVAL, { x: 8.55, y, w: 0.6, h: 0.6, fill: { color: C.accent1 }, line: { color: C.accent1 }, objectName: "Demo step " + (i + 1) });
    T(sl, String(i + 1), { x: 8.55, y, w: 0.6, h: 0.6, fontSize: 18, bold: true, color: C.background1, align: "center", valign: "middle" });
    T(sl, s[0], { x: 9.35, y: y - 0.02, w: 3.4, h: 0.4, fontSize: 16, bold: true, color: C.text2 });
    T(sl, s[1], { x: 9.35, y: y + 0.4, w: 3.4, h: 1.05, fontSize: 13, color: C.text1 });
  });
  T(sl, [
    { text: "Model 1 runs inside the browser. Try it: " },
    { text: "don4chnge.github.io/safe-campus-certificate/demo", options: { hyperlink: { url: "https://don4chnge.github.io/safe-campus-certificate/demo/", tooltip: "Open the live demo" }, color: C.accent1, underline: { style: "sng" } } },
  ], { x: 0.6, y: 6.15, w: 12.1, h: 0.4, fontSize: 13, color: C.accent6 });
}

// ---------- 18. Close ----------
{
  const sl = newSlide(18, "DARK");
  sl.addImage({ path: A("seal.png"), x: 9.6, y: 0.5, w: 3.1, h: 3.1, objectName: "Certificate seal" });
  const three = [["Protests continue", "A peaceful protest never counts against anyone"], ["Damage falls", "About 14% net saving for Sasria in the simulated data"], ["Rights stay", "SRC co-signs, students answer a free-to-protest survey"]];
  three.forEach((t, i) => {
    T(sl, t[0], { x: 0.7 + i * 2.95, y: 3.35, w: 2.8, h: 0.5, fontSize: 20, bold: true, color: C.accent4 });
    T(sl, t[1], { x: 0.7 + i * 2.95, y: 3.85, w: 2.75, h: 0.8, fontSize: 13, color: C.background1 });
  });
  T(sl, [{ text: "Next: ", options: { bold: true, color: C.accent4 } }, { text: "a pilot with a few TVET colleges and one university, an independent assessor, and a marshals-present field in Sasria's incident records.", options: { breakLine: true } },
    { text: "Limits: ", options: { bold: true, color: C.accent4 } }, { text: "Sasria's data is simulated, and our results show links, not proof of cause." }],
    { x: 0.7, y: 4.85, w: 8.6, h: 1.0, fontSize: 14, color: C.background1, paraSpaceAfter: 6 });
  T(sl, "Thank you. Questions?", { x: 0.7, y: 6.15, w: 6, h: 0.7, fontSize: 30, bold: true, color: C.background1 });
  card(sl, 8.0, 6.05, 4.75, 0.95, C.background1, "Logo card");
  sl.addImage({ path: A("dirisa_sdc.png"), x: 8.2, y: 6.12, w: 1.2, h: 0.81, objectName: "DIRISA SDC logo" });
  sl.addImage({ path: A("nicis_dirisa.png"), x: 9.6, y: 6.15, w: 1.55, h: 0.745, objectName: "NICIS DIRISA logo" });
  sl.addImage({ path: A("eduvos.png"), x: 11.3, y: 6.25, w: 1.3, h: 0.48, objectName: "Eduvos logo" });
}

(async () => {
  const out = "/home/claude/pres/Safe_Campus_Final_Presentation.pptx";
  await pres.writeFile({ fileName: out });
  await applyTheme(out, THEME);
  console.log("written", out);
})();
