// Adds a column to a chapter in which the reader, once signed in, writes and keeps a translation of each
// sentence. tools/build_site.py adds it to the pages published on Cloudflare, where worker.js answers it.
"use strict";

(function () {
  const sentences = Array.from(document.querySelectorAll("section.sentence"));
  const controls = document.querySelector("header .controls");
  if (sentences.length === 0 || !controls) {
    return;
  }

  const store = new URL("own-translations/", document.currentScript.src);
  const chapter = sentences[0].id.replace(/-sentence-.*$/, "");
  const unsaved = new Set();

  function signInAddress() {
    const address = new URL("sign-in", store);
    address.searchParams.set("return", location.pathname + location.hash);
    return address.href;
  }

  function buildSignInLink(text) {
    const link = document.createElement("a");
    link.href = signInAddress();
    link.textContent = text;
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

  function describeSaved(savedAt) {
    const moment = new Date(savedAt).toLocaleString(undefined, { dateStyle: "medium", timeStyle: "short" });
    return `Saved ${moment}`;
  }

  function addEditor(sentence, saved) {
    const editor = document.createElement("div");
    editor.className = "own-translation";
    const text = document.createElement("textarea");
    text.lang = "en";
    text.rows = 3;
    text.setAttribute("aria-label", `My translation of ${sentence.id}`);
    text.value = saved ? saved.translation : "";
    const save = document.createElement("button");
    save.type = "button";
    save.textContent = "Save";
    save.disabled = true;
    const state = document.createElement("span");
    state.setAttribute("role", "status");
    state.textContent = saved ? describeSaved(saved.saved_at) : "";
    editor.append(text, save, state);
    sentence.querySelector('p[lang="en"]').after(editor);

    let kept = text.value;
    let isSaving = false;

    function compare() {
      const isChanged = text.value !== kept;
      save.disabled = isSaving || !isChanged;
      if (isChanged) {
        unsaved.add(sentence.id);
      } else {
        unsaved.delete(sentence.id);
      }
      return isChanged;
    }

    async function keep() {
      if (isSaving || !compare()) {
        return;
      }
      const translation = text.value;
      isSaving = true;
      save.disabled = true;
      state.textContent = "Saving";
      try {
        const result = await ask(sentence.id, {
          method: "PUT",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ translation: translation }),
        });
        if (result) {
          kept = translation;
          state.textContent = result.saved_at ? describeSaved(result.saved_at) : "Removed";
        } else {
          const link = buildSignInLink("sign in again");
          link.target = "_blank";
          state.replaceChildren("Not saved: ", link, ", then save.");
        }
      } catch (error) {
        state.textContent = `Not saved: ${error.message}`;
      }
      isSaving = false;
      if (compare() && kept === translation) {
        state.textContent = "Changed since it was saved";
      }
    }

    text.addEventListener("input", function () {
      if (!isSaving) {
        state.textContent = compare() ? "Not saved" : "";
      }
    });
    text.addEventListener("keydown", function (event) {
      if (event.key === "Enter" && (event.metaKey || event.ctrlKey)) {
        event.preventDefault();
        keep();
      }
    });
    save.addEventListener("click", keep);
  }

  function showColumn(savedTranslations) {
    const savedBySentence = new Map(
      savedTranslations.map(function (saved) {
        return [saved.sentence_identifier, saved];
      }),
    );
    for (const sentence of sentences) {
      addEditor(sentence, savedBySentence.get(sentence.id));
    }
    const heading = document.createElement("h2");
    heading.textContent = "My translation";
    document.querySelector(".column-headings").append(heading);
    document.body.classList.add("has-own-translations");
    // The sentences have moved: scans.js finds its place again on a resize.
    window.dispatchEvent(new Event("resize"));
    window.addEventListener("beforeunload", function (event) {
      if (unsaved.size > 0) {
        event.preventDefault();
      }
    });
  }

  async function start() {
    const notice = document.createElement("span");
    notice.className = "own-translations-notice";
    try {
      const savedTranslations = await ask(chapter);
      if (savedTranslations) {
        showColumn(savedTranslations);
        return;
      }
      notice.append(buildSignInLink("Sign in to write your own translation"));
    } catch (error) {
      notice.textContent = `Your translations could not be loaded: ${error.message}`;
    }
    controls.append(notice);
  }

  start();
})();
