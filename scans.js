// Keeps the scan column of a chapter on the place in the plate where the sentence being read begins.
// Optional: without it the scan column scrolls by hand and the page reads the same (CONVENTIONS.md section 4).
"use strict";

(function () {
  const scanColumn = document.querySelector("aside.scans");
  const sentences = Array.from(document.querySelectorAll("section.sentence[data-patrologia-graeca]"));
  if (!scanColumn || sentences.length === 0) {
    return;
  }

  // Where each marginal letter's band begins on a plate, and where the column's text ends, as a share of
  // the plate's height. Measured on page n339 of patrologicursus11migngoog; the other plates differ by a line or two.
  const BAND_TOPS = { A: 0.11, B: 0.33, C: 0.52, D: 0.74 };
  const TEXT_BOTTOM = 0.83;
  const BAND_BOTTOMS = { A: BAND_TOPS.B, B: BAND_TOPS.C, C: BAND_TOPS.D, D: TEXT_BOTTOM };
  // The reading line: the height in the window, as a share, at which a sentence counts as the one being read,
  // and at which its place in the plate is held.
  const READING_LINE = 0.3;

  const figures = new Map();
  for (const figure of scanColumn.querySelectorAll("figure.scan")) {
    const marker = document.createElement("span");
    marker.className = "scan-marker";
    marker.setAttribute("aria-hidden", "true");
    figure.querySelector(".plate a").append(marker);
    figures.set(figure.dataset.patrologiaGraecaColumn, { figure: figure, marker: marker });
  }

  // Each sentence's column and band, and its place among the sentences that begin in the same band.
  const places = sentences.map(function (sentence) {
    const reference = sentence.dataset.patrologiaGraeca;
    return { column: reference.slice(0, -1), band: reference.slice(-1) };
  });
  places.forEach(function (place, index) {
    const sameBand = places.filter(function (other) {
      return other.column === place.column && other.band === place.band;
    });
    place.indexInBand = sameBand.indexOf(place);
    place.sentencesInBand = sameBand.length;
    place.sentence = sentences[index];
  });

  let current = null;

  function sentenceAtReadingLine(line) {
    let low = 0;
    let high = sentences.length - 1;
    while (low < high) {
      const middle = Math.ceil((low + high) / 2);
      if (sentences[middle].getBoundingClientRect().top <= line) {
        low = middle;
      } else {
        high = middle - 1;
      }
    }
    return low;
  }

  function follow() {
    const line = window.innerHeight * READING_LINE;
    const place = places[sentenceAtReadingLine(line)];
    const shown = figures.get(place.column);
    if (!shown) {
      return;
    }
    const box = place.sentence.getBoundingClientRect();
    const progress = Math.min(Math.max((line - box.top) / box.height, 0), 1);
    const bandTop = BAND_TOPS[place.band];
    const bandHeight = BAND_BOTTOMS[place.band] - bandTop;
    const share = bandTop + (bandHeight * (place.indexInBand + progress)) / place.sentencesInBand;

    const image = shown.figure.querySelector("img");
    const imageTop = shown.figure.offsetTop + image.offsetTop;
    scanColumn.scrollTop = imageTop + share * image.offsetHeight - scanColumn.clientHeight * READING_LINE;

    if (current && current !== shown) {
      current.figure.classList.remove("current");
    }
    shown.figure.classList.add("current");
    shown.marker.style.top = (share * 100).toFixed(2) + "%";
    current = shown;
  }

  let frameRequested = false;
  function requestFollow() {
    if (!frameRequested) {
      frameRequested = true;
      window.requestAnimationFrame(function () {
        frameRequested = false;
        follow();
      });
    }
  }

  // The stylesheet reserves each plate's height before it loads; a plate of another size moves the ones below it.
  for (const image of scanColumn.querySelectorAll("img")) {
    image.addEventListener("load", requestFollow);
  }
  window.addEventListener("scroll", requestFollow, { passive: true });
  window.addEventListener("resize", requestFollow);
  window.addEventListener("hashchange", requestFollow);
  requestFollow();
})();
