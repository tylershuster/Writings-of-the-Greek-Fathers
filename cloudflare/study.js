// The study view of a chapter, for the translator once signed in. The reader writes a translation of each
// sentence before seeing the project's, looks up its words one step at a time, and marks the words they know.
// tools/build_site.py adds it to the pages published on Cloudflare, where worker.js keeps what is written, and
// writes words.json, the word index of the whole work.
"use strict";

(function () {
  const sentences = Array.from(document.querySelectorAll("section.sentence"));
  const words = Array.from(document.querySelectorAll('section.sentence > p[lang="grc"] .word'));
  const controls = document.querySelector("header .controls");
  const coverEnglish = document.getElementById("hide-english");
  if (sentences.length === 0 || !controls || !coverEnglish) {
    return;
  }

  const site = new URL(".", document.currentScript.src);
  const store = new URL("own-translations/", site);
  const chapter = sentences[0].id.replace(/-sentence-.*$/, "");
  const AUTOSAVE_DELAY = 1500;

  // ---- The store

  function signInAddress() {
    const address = new URL("sign-in", store);
    address.searchParams.set("return", location.pathname + location.hash);
    return address.href;
  }

  function buildSignInLink(text) {
    const link = build("a", { href: signInAddress() }, text);
    // The page the reader returns to is the sentence they are at when they follow the link.
    link.addEventListener("click", function () {
      link.href = signInAddress();
    });
    return link;
  }

  /** The store's answer, or null when Access sends the request to its sign-in page. */
  async function ask(name, options) {
    const response = await fetch(new URL(name, store), { redirect: "manual", ...options });
    if (response.type === "opaqueredirect") {
      return null;
    }
    if (!response.ok) {
      throw new Error(`the server answered ${response.status}`);
    }
    return response.json();
  }

  function put(name, body) {
    return ask(name, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
  }

  // ---- Small helpers

  function build(name, attributes, ...children) {
    const element = document.createElement(name);
    for (const [attribute, value] of Object.entries(attributes ?? {})) {
      element.setAttribute(attribute, value);
    }
    element.append(...children);
    return element;
  }

  function buildButton(text, act) {
    const button = build("button", { type: "button" }, text);
    button.addEventListener("click", act);
    return button;
  }

  /** Keeps a checkbox as the reader last left it, in this browser. */
  function rememberCheckbox(checkbox, name, isCheckedAtFirst) {
    const key = `study-${name}`;
    const kept = localStorage.getItem(key);
    checkbox.checked = kept === null ? isCheckedAtFirst : kept === "true";
    checkbox.addEventListener("change", function () {
      localStorage.setItem(key, checkbox.checked);
    });
    return checkbox;
  }

  function countOf(number, singular, plural = singular + "s") {
    return `${number} ${number === 1 ? singular : plural}`;
  }

  /** "xanthopoulos-ecclesiastical-history-book-01-chapter-13-sentence-004" as "1.13.004". */
  function shortReference(identifier) {
    const [, book, chapterNumber, sentence] = identifier.match(/-book-(\d+)-chapter-(\d+)-sentence-(\w+)$/);
    return `${Number(book)}.${chapterNumber}.${sentence}`;
  }

  // ---- Writing: one editor for each sentence

  const editors = new Map();
  const progress = build("span", { class: "study-progress", role: "status" });

  function showProgress() {
    const all = Array.from(editors.values());
    const translated = all.filter((editor) => editor.isTranslated()).length;
    const compared = all.filter((editor) => editor.isCompared()).length;
    progress.textContent = `${translated} of ${countOf(all.length, "sentence")} translated, ${compared} compared.`;
  }

  function describeSaved(savedAt) {
    const moment = new Date(savedAt).toLocaleString(undefined, { dateStyle: "medium", timeStyle: "short" });
    return `Saved ${moment}`;
  }

  function goTo(sentence) {
    editors.get(sentence).text.focus({ preventScroll: true });
    sentence.scrollIntoView({ block: "start" });
  }

  function addEditor(sentence, saved) {
    const text = build("textarea", { lang: "en", rows: 3, "aria-label": `My translation of ${sentence.id}` });
    text.value = saved?.translation ?? "";
    const compareButton = buildButton("", function () {
      if (sentence.classList.contains("compared")) {
        cover();
      } else {
        compare();
      }
    });
    const state = build("span", { role: "status" }, saved ? describeSaved(saved.saved_at) : "");
    sentence
      .querySelector('p[lang="en"]')
      .before(build("div", { class: "own-translation" }, text, compareButton, state));

    let kept = text.value;
    let isCompared = Boolean(saved?.compared_at);
    let isComparisonKept = isCompared;
    let isSaving = false;
    let timer;

    function hasText() {
      return text.value.trim() !== "";
    }

    function isUnsaved() {
      return text.value !== kept || (isCompared && !isComparisonKept && hasText());
    }

    async function keep() {
      clearTimeout(timer);
      if (isSaving || !isUnsaved()) {
        return;
      }
      const translation = text.value;
      const comparison = isCompared;
      isSaving = true;
      state.textContent = "Saving";
      let isKept = false;
      try {
        const result = await put(sentence.id, { translation: translation, compared: comparison });
        if (result) {
          isKept = true;
          kept = translation;
          isComparisonKept = comparison && Boolean(result.saved_at);
          state.textContent = result.saved_at ? describeSaved(result.saved_at) : "Removed";
        } else {
          const link = buildSignInLink("sign in again");
          link.target = "_blank";
          state.replaceChildren("Not saved: ", link, ", then come back here.");
        }
      } catch (error) {
        state.textContent = `Not saved: ${error.message}`;
      }
      isSaving = false;
      showProgress();
      if (isKept && isUnsaved()) {
        keep();
      }
    }

    function setCompared(isUncovered) {
      sentence.classList.toggle("compared", isUncovered);
      compareButton.textContent = isUncovered ? "Cover the project's translation" : "Compare";
    }

    function compare() {
      setCompared(true);
      sentence.querySelector("details.reasoning").open = true;
      isCompared = true;
      keep();
      showProgress();
    }

    function cover() {
      setCompared(false);
      sentence.querySelector("details.reasoning").open = false;
    }

    text.addEventListener("input", function () {
      clearTimeout(timer);
      timer = setTimeout(keep, AUTOSAVE_DELAY);
      if (!isSaving) {
        state.textContent = isUnsaved() ? "Not saved" : "";
      }
    });
    text.addEventListener("blur", keep);
    text.addEventListener("keydown", function (event) {
      if (event.key === "Escape") {
        event.preventDefault();
        select(sentence.querySelector('p[lang="grc"] .word[tabindex="0"]'));
      } else if (event.key === "Enter" && (event.metaKey || event.ctrlKey)) {
        event.preventDefault();
        if (coverEnglish.checked && !sentence.classList.contains("compared")) {
          compare();
          return;
        }
        keep();
        const next = sentences[sentences.indexOf(sentence) + 1];
        if (next) {
          goTo(next);
        }
      }
    });

    setCompared(isCompared);
    editors.set(sentence, {
      text: text,
      keep: keep,
      isUnsaved: isUnsaved,
      isTranslated: hasText,
      isCompared: () => isCompared,
    });
  }

  // ---- The words

  const wordStates = new Map(); // lemma: "learning" or "learnt"
  const wordView = build("div", { class: "word-view" });
  const uncoverAtOnce = build("input", { type: "checkbox" });
  let index = null;
  let knownLemmas = new Set(); // known-lemmas.tsv: only their hard forms are annotated, so they are not marked
  let selected = null;
  let uncovered = 0;

  /** As tools/build_chapter.py normalises a form: lower case, the grave turned acute. */
  function normaliseForm(form) {
    return form.toLowerCase().normalize("NFD").replace(/\u0300/g, "\u0301").normalize("NFC");
  }

  /** The word's parse, or for a known word each parse its form may have. */
  function parsesOf(word) {
    return word.dataset.parse ? [word.dataset.parse] : (index?.known_forms[normaliseForm(word.textContent)] ?? []);
  }

  /** The case, gender and number of a parse, as "genitive-feminine-singular", or null. */
  function agreementOf(parse) {
    const pattern =
      /(?:nominative|genitive|dative|accusative|vocative)-(?:masculine|feminine|neuter)-(?:singular|dual|plural)/;
    return parse.match(pattern)?.[0] ?? null;
  }

  function showWordStates() {
    for (const word of words) {
      const state = wordStates.get(word.dataset.lemma);
      word.classList.toggle("learning", state === "learning");
      word.classList.toggle("learnt", state === "learnt");
    }
  }

  async function setWordState(lemma, state) {
    const former = wordStates.get(lemma);
    wordStates.set(lemma, state);
    showWordStates();
    let problem = "";
    try {
      if (!(await put(`words/${encodeURIComponent(lemma)}`, { state: state }))) {
        problem = "Not saved: sign in again by reloading the page.";
      }
    } catch (error) {
      problem = `Not saved: ${error.message}`;
    }
    if (problem) {
      if (former) {
        wordStates.set(lemma, former);
      } else {
        wordStates.delete(lemma);
      }
      showWordStates();
    }
    wordProblem.textContent = problem;
  }

  /** Whether the word's lemma is one the reader may mark as known. */
  function isMarkable(word) {
    return Boolean(word.dataset.gloss) && !knownLemmas.has(word.dataset.lemma);
  }

  function toggleLearnt() {
    const lemma = selected.dataset.lemma;
    setWordState(lemma, wordStates.get(lemma) === "learnt" ? "learning" : "learnt");
    showWord();
  }

  function fieldsOf(word) {
    const fields = [{ name: "Lemma", value: build("span", { lang: "grc" }, word.dataset.lemma) }];
    const parses = parsesOf(word);
    if (parses.length > 0) {
      const text = parses.map((parse) => parse.replaceAll("-", " ")).join("; or ");
      fields.push({ name: "Parse", value: word.dataset.parse ? text : `${text} (from the Morpheus parser)` });
    }
    if (word.dataset.gloss) {
      fields.push({ name: "Gloss", value: word.dataset.gloss });
    }
    return fields;
  }

  /** Marks the words of the sentence that share the selected word's case, gender and number. */
  function showAgreement() {
    for (const word of document.querySelectorAll(".word.agrees")) {
      word.classList.remove("agrees");
    }
    if (!selected || uncovered < 2) {
      return;
    }
    const wanted = new Set(parsesOf(selected).map(agreementOf).filter(Boolean));
    for (const word of selected.closest("p").querySelectorAll(".word")) {
      if (word !== selected && parsesOf(word).some((parse) => wanted.has(agreementOf(parse)))) {
        word.classList.add("agrees");
      }
    }
  }

  function select(word) {
    if (selected) {
      selected.removeAttribute("aria-current");
    }
    // One word of a sentence is in the tab order; the arrow keys reach the others.
    for (const other of word.closest("p").querySelectorAll('.word[tabindex="0"]')) {
      other.tabIndex = -1;
    }
    word.tabIndex = 0;
    word.setAttribute("aria-current", "true");
    selected = word;
    uncovered = uncoverAtOnce.checked ? fieldsOf(word).length : 0;
    word.focus();
    noteLookUp();
    showWord();
  }

  function uncoverNext() {
    uncovered = Math.min(uncovered + 1, fieldsOf(selected).length);
    noteLookUp();
    showWord();
  }

  /** A word whose gloss had to be uncovered is one being learnt, unless the reader has said they know it. */
  function noteLookUp() {
    const isGlossUncovered = isMarkable(selected) && uncovered === fieldsOf(selected).length;
    if (isGlossUncovered && !wordStates.has(selected.dataset.lemma)) {
      setWordState(selected.dataset.lemma, "learning");
    }
  }

  function buildDictionaryLink(lemma) {
    const address = `https://logeion.uchicago.edu/${encodeURIComponent(lemma)}`;
    return build("a", { href: address, target: "_blank", rel: "noopener" }, "Look it up in Logeion");
  }

  /** What names.tsv and glossary.tsv say of the lemma. */
  function buildTableEntries(lemma) {
    const entries = [];
    const name = index.names[lemma];
    if (name) {
      entries.push(build("p", {}, `Name: ${name.english}${name.identification ? `, ${name.identification}` : ""}`));
    }
    const term = index.glossary[lemma];
    if (term) {
      const details = [term.alternatives && `not ${term.alternatives}`, term.reason].filter(Boolean).join("; ");
      entries.push(build("p", {}, `The project's rendering: ${term.english}${details ? ` (${details})` : ""}`));
    }
    return entries;
  }

  function buildPlace([sentenceNumber, wordNumber, parseNumber, gloss]) {
    const [identifier, greek] = index.sentences[sentenceNumber];
    const pieces = greek.split(" ");
    const before = pieces.slice(Math.max(0, wordNumber - 4), wordNumber).join(" ");
    const after = pieces.slice(wordNumber + 1, wordNumber + 5).join(" ");
    const page = index.chapters[identifier.replace(/-sentence-.*$/, "")];
    return build(
      "li",
      {},
      build("a", { href: new URL(`${page}#${identifier}`, site).href }, shortReference(identifier)),
      " ",
      build("span", { lang: "grc" }, `${before} `, build("b", {}, pieces[wordNumber]), ` ${after}`),
      build("span", { class: "place-annotation" }, `${index.parses[parseNumber].replaceAll("-", " ")}: ${gloss}`),
    );
  }

  /** The other places of the lemma in the work, those in this chapter's text included. */
  function buildPlaces(word) {
    const sentence = word.closest("section.sentence");
    const wordNumber = countSpacesBefore(word);
    const places = (index.lemmas[word.dataset.lemma] ?? []).filter(function (place) {
      return index.sentences[place[0]][0] !== sentence.id || place[1] !== wordNumber;
    });
    if (places.length === 0) {
      return [build("h3", {}, word.dataset.gloss ? "Nowhere else in the work so far" : "Annotated nowhere so far")];
    }
    const heading = `${word.dataset.gloss ? "Elsewhere" : "Annotated"} in the work: ${countOf(places.length, "place")}`;
    return [build("h3", {}, heading), build("ol", {}, ...places.map(buildPlace))];
  }

  function countSpacesBefore(word) {
    const range = document.createRange();
    range.setStart(word.closest("p"), 0);
    range.setEndBefore(word);
    return range.toString().split(" ").length - 1;
  }

  function showWord() {
    showAgreement();
    if (!selected) {
      wordView.replaceChildren(build("p", {}, "Choose a Greek word to study it here."));
      return;
    }
    const word = selected;
    const lemma = word.dataset.lemma;
    const fields = fieldsOf(word);
    const list = build("dl", {});
    fields.forEach(function (field, position) {
      const value = build("dd", {});
      if (position < uncovered) {
        value.append(field.value);
      } else if (position === uncovered) {
        value.append(
          buildButton("Uncover", function () {
            uncoverNext();
            word.focus({ preventScroll: true });
          }),
        );
      } else {
        value.append("covered");
      }
      list.append(build("dt", {}, field.name), value);
    });
    const parts = [build("p", { class: "studied-word", lang: "grc" }, word.textContent), list];
    if (isMarkable(word)) {
      const isLearnt = build("input", { type: "checkbox" });
      isLearnt.checked = wordStates.get(lemma) === "learnt";
      isLearnt.addEventListener("change", function () {
        toggleLearnt();
        word.focus({ preventScroll: true });
      });
      parts.push(build("p", {}, build("label", {}, isLearnt, " I know this word")));
    }
    if (uncovered === fields.length) {
      if (index) {
        parts.push(...buildTableEntries(lemma), build("p", {}, buildDictionaryLink(lemma)), ...buildPlaces(word));
      } else {
        parts.push(build("p", {}, buildDictionaryLink(lemma)));
      }
    }
    wordView.replaceChildren(...parts);
  }

  // ---- The words of the chapter

  const chapterView = build("div", { class: "chapter-view" });

  function showChapterWords() {
    const firstPlaces = new Map();
    const counts = new Map();
    for (const word of words) {
      const lemma = word.dataset.lemma;
      if (isMarkable(word) && word.dataset.parse !== "numeral" && !index.names[lemma]) {
        counts.set(lemma, (counts.get(lemma) ?? 0) + 1);
        if (!firstPlaces.has(lemma)) {
          firstPlaces.set(lemma, word);
        }
      }
    }
    const lemmas = Array.from(counts.keys())
      .filter((lemma) => wordStates.get(lemma) !== "learnt")
      .sort((one, other) => index.lemmas[other].length - index.lemmas[one].length);
    const rows = lemmas.map(function (lemma) {
      const isLearnt = build("input", { type: "checkbox", "aria-label": `I know ${lemma}` });
      isLearnt.addEventListener("change", function () {
        setWordState(lemma, isLearnt.checked ? "learnt" : "learning");
      });
      const button = buildButton(lemma, function () {
        showView(wordView);
        select(firstPlaces.get(lemma));
      });
      button.lang = "grc";
      return build(
        "tr",
        {},
        build("td", {}, button),
        build("td", {}, String(counts.get(lemma))),
        build("td", {}, String(index.lemmas[lemma].length)),
        build("td", {}, isLearnt),
      );
    });
    const headings = ["Word", "Here", "In the work", "I know it"].map((text) => build("th", { scope: "col" }, text));
    chapterView.replaceChildren(
      build("p", {}, `${countOf(lemmas.length, "word")} not yet marked as known, the commonest in the work first.`),
      build("table", {}, build("thead", {}, build("tr", {}, ...headings)), build("tbody", {}, ...rows)),
    );
  }

  // ---- The panel under the scan

  const wordProblem = build("p", { class: "word-problem", role: "status" });
  const viewButtons = new Map([
    [wordView, buildButton("Word", () => showView(wordView))],
    [chapterView, buildButton("Words of this chapter", () => showView(chapterView))],
  ]);

  function showView(shown) {
    for (const [view, button] of viewButtons) {
      view.hidden = view !== shown;
      button.setAttribute("aria-pressed", String(view === shown));
    }
    if (shown === chapterView) {
      showChapterWords();
    }
  }

  function addPanel() {
    const settings = build("label", {}, rememberCheckbox(uncoverAtOnce, "uncover-at-once", false), " Uncover all at once");
    const panel = build(
      "aside",
      { class: "word-panel", "aria-label": "Words" },
      build("div", { class: "word-panel-head" }, ...viewButtons.values(), settings),
      wordProblem,
      wordView,
      chapterView,
    );
    viewButtons.get(chapterView).disabled = true;
    const scans = document.querySelector("aside.scans");
    const reference = build("div", { class: "reference" });
    scans.before(reference);
    reference.append(scans, panel);
    showView(wordView);
    showWord();
  }

  function followKeysAndPointer() {
    const text = document.querySelector(".sentences");
    text.addEventListener("click", function (event) {
      const word = event.target.closest('p[lang="grc"] .word');
      if (!word) {
        return;
      }
      showView(wordView);
      if (word === selected) {
        uncoverNext();
      } else {
        select(word);
      }
    });
    text.addEventListener("focusin", function (event) {
      if (event.target !== selected && event.target.matches('p[lang="grc"] .word:focus-visible')) {
        select(event.target);
      }
    });
    text.addEventListener("keydown", function (event) {
      if (event.target !== selected || event.metaKey || event.ctrlKey || event.altKey) {
        return;
      }
      if (event.key === "ArrowLeft" || event.key === "ArrowRight") {
        const neighbour = words[words.indexOf(selected) + (event.key === "ArrowRight" ? 1 : -1)];
        if (neighbour) {
          select(neighbour);
        }
      } else if (event.key === " ") {
        uncoverNext();
      } else if (event.key === "Enter") {
        editors.get(selected.closest("section.sentence")).text.focus();
      } else if (event.code === "KeyK" && isMarkable(selected)) {
        toggleLearnt();
      } else {
        return;
      }
      event.preventDefault();
    });
  }

  function prepareWords() {
    for (const word of words) {
      word.tabIndex = -1;
      word.setAttribute("role", "button");
    }
    for (const sentence of sentences) {
      sentence.querySelector('p[lang="grc"] .word').tabIndex = 0;
    }
    showWordStates();
  }

  /** Classes for the finite verbs, participles and infinitives, which "Mark the verbs" colours. */
  function classifyVerbs() {
    const kinds = { verb: "finite-verb", participle: "participle", infinitive: "infinitive" };
    for (const word of words) {
      const kind = kinds[parsesOf(word)[0]?.split("-")[0]];
      if (kind) {
        word.classList.add(kind);
      }
    }
  }

  async function loadIndex() {
    try {
      const response = await fetch(new URL("words.json", site));
      if (!response.ok) {
        throw new Error(`the server answered ${response.status}`);
      }
      index = await response.json();
      knownLemmas = new Set(index.known_lemmas);
      viewButtons.get(chapterView).disabled = false;
      classifyVerbs();
      showWord();
    } catch (error) {
      wordProblem.textContent = `The word index could not be loaded: ${error.message}`;
    }
  }

  // ---- The page

  function addControls() {
    rememberCheckbox(coverEnglish, "cover-english", true);
    coverEnglish.nextSibling.textContent = " Cover the English of each sentence until I compare";
    const markVerbs = rememberCheckbox(build("input", { type: "checkbox", id: "mark-verbs" }), "mark-verbs", false);
    const legend = ["finite-verb", "participle", "infinitive"].flatMap(function (kind, position) {
      return [position === 0 ? "" : ", ", build("span", { class: kind }, `${kind.replace("-", " ")}s`)];
    });
    const keys = [
      ["In the translation", "⌘ or Ctrl + Enter: compare, then go to the next sentence. Esc: go to the Greek."],
      ["In the Greek", "← →: the word before or after. Space: uncover the next step. K: I know this word. Enter: go to the translation."],
    ].flatMap(([place, text]) => [build("dt", {}, place), build("dd", {}, text)]);
    controls.after(
      build(
        "div",
        { class: "controls study-controls" },
        build("label", { class: "mark-verbs" }, markVerbs, " Mark the verbs: ", ...legend),
        progress,
        build("details", {}, build("summary", {}, "Keys"), build("dl", {}, ...keys)),
      ),
    );
  }

  function showStudyView(savedTranslations, savedWords) {
    const savedBySentence = new Map(savedTranslations.map((saved) => [saved.sentence_identifier, saved]));
    for (const sentence of sentences) {
      addEditor(sentence, savedBySentence.get(sentence.id));
    }
    for (const saved of savedWords) {
      wordStates.set(saved.lemma, saved.state);
    }
    document.querySelector(".column-headings h2:last-child").textContent = "My translation";
    addControls();
    addPanel();
    prepareWords();
    followKeysAndPointer();
    showProgress();
    document.body.classList.add("studying");
    // The sentences have moved: scans.js finds its place again on a resize.
    window.dispatchEvent(new Event("resize"));
    if (location.hash) {
      document.getElementById(location.hash.slice(1))?.scrollIntoView();
    }
    // A translation refused while signed out is saved when the reader comes back from signing in.
    window.addEventListener("focus", function () {
      for (const editor of editors.values()) {
        editor.keep();
      }
    });
    window.addEventListener("beforeunload", function (event) {
      if (Array.from(editors.values()).some((editor) => editor.isUnsaved())) {
        event.preventDefault();
      }
    });
    loadIndex();
  }

  async function start() {
    const notice = build("span", { class: "study-notice" });
    try {
      const [savedTranslations, savedWords] = await Promise.all([ask(chapter), ask("words")]);
      if (savedTranslations && savedWords) {
        showStudyView(savedTranslations, savedWords);
        return;
      }
      notice.append(buildSignInLink("Sign in to study this chapter and write your own translation"));
    } catch (error) {
      notice.textContent = `Your translations could not be loaded: ${error.message}`;
    }
    controls.append(notice);
  }

  start();
})();
