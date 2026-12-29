// Stores and returns the reader's own translations and word list. Every other address is a static file, which Cloudflare
// serves without running this Worker.
//
// Cloudflare Access protects own-translations/ and signs each request it lets through. The signature is
// checked here too, so a missing or wrong Access application exposes nothing.
import { createRemoteJWKSet, jwtVerify } from "jose";

const SITE_PATH = "/writings-of-the-greek-fathers/";
const TRANSLATIONS_PATH = SITE_PATH + "own-translations/";
const CHAPTER_PATTERN = /^[a-z-]+-book-\d\d-chapter-\d\d$/;
const WORDS_PATTERN = /^words\/([^/]+)$/;
const WORD_STATES = ["learning", "learnt"];
const LONGEST_LEMMA = 100;
const SENTENCE_PATTERN = /^[a-z-]+-book-\d\d-chapter-\d\d-sentence-\d\d\d[a-z]?$/;

let signingKeys;

/** The email address of the person Access signed in, or null. */
async function readTranslator(request, environment) {
  const token = request.headers.get("Cf-Access-Jwt-Assertion");
  if (!token || !environment.ACCESS_TEAM_DOMAIN || !environment.ACCESS_AUDIENCE) {
    return null;
  }
  signingKeys ??= createRemoteJWKSet(new URL("/cdn-cgi/access/certs", environment.ACCESS_TEAM_DOMAIN));
  try {
    const { payload } = await jwtVerify(token, signingKeys, {
      issuer: environment.ACCESS_TEAM_DOMAIN,
      audience: environment.ACCESS_AUDIENCE,
    });
    return payload.email || null;
  } catch (error) {
    console.error("Access token refused:", error.message);
    return null;
  }
}

function answer(body, status = 200) {
  return Response.json(body, { status, headers: { "Cache-Control": "no-store" } });
}

/** Access has signed the reader in by the time this runs; send them back to the page they came from. */
function returnToPage(address) {
  const page = new URL(address.searchParams.get("return") ?? SITE_PATH, address);
  const isOnSite = page.origin === address.origin && page.pathname.startsWith(SITE_PATH);
  return new Response(null, {
    status: 302,
    headers: { Location: isOnSite ? page.pathname + page.search + page.hash : SITE_PATH, "Cache-Control": "no-store" },
  });
}

async function readChapter(database, translator, chapter) {
  const { results } = await database
    .prepare(
      "SELECT sentence_identifier, translation, saved_at, compared_at FROM own_translations " +
        "WHERE translator = ? AND sentence_identifier GLOB ?",
    )
    .bind(translator, `${chapter}-sentence-*`)
    .all();
  return answer(results);
}

async function saveSentence(database, translator, sentence, request) {
  const body = await request.json().catch(() => null);
  if (typeof body?.translation !== "string") {
    return answer({ error: "The request holds no translation." }, 400);
  }
  if (body.translation.trim() === "") {
    await database
      .prepare("DELETE FROM own_translations WHERE translator = ? AND sentence_identifier = ?")
      .bind(translator, sentence)
      .run();
    return answer({ saved_at: null });
  }
  const savedAt = new Date().toISOString();
  // The first comparison is the one kept.
  await database
    .prepare(
      "INSERT INTO own_translations (translator, sentence_identifier, translation, saved_at, compared_at) " +
        "VALUES (?, ?, ?, ?, ?) ON CONFLICT (translator, sentence_identifier) " +
        "DO UPDATE SET translation = excluded.translation, saved_at = excluded.saved_at, " +
        "compared_at = COALESCE(own_translations.compared_at, excluded.compared_at)",
    )
    .bind(translator, sentence, body.translation, savedAt, body.compared === true ? savedAt : null)
    .run();
  return answer({ saved_at: savedAt });
}

async function readWords(database, translator) {
  const { results } = await database
    .prepare("SELECT lemma, state FROM own_words WHERE translator = ?")
    .bind(translator)
    .all();
  return answer(results);
}

async function saveWord(database, translator, encodedLemma, request) {
  const lemma = decodeURIComponent(encodedLemma);
  const body = await request.json().catch(() => null);
  if (lemma.length > LONGEST_LEMMA || !WORD_STATES.includes(body?.state)) {
    return answer({ error: "The request holds no word with a state." }, 400);
  }
  const savedAt = new Date().toISOString();
  await database
    .prepare(
      "INSERT INTO own_words (translator, lemma, state, saved_at) VALUES (?, ?, ?, ?) " +
        "ON CONFLICT (translator, lemma) DO UPDATE SET state = excluded.state, saved_at = excluded.saved_at",
    )
    .bind(translator, lemma, body.state, savedAt)
    .run();
  return answer({ saved_at: savedAt });
}

export default {
  async fetch(request, environment) {
    const address = new URL(request.url);
    if (!address.pathname.startsWith(TRANSLATIONS_PATH)) {
      return new Response("Not found", { status: 404 });
    }
    const translator = await readTranslator(request, environment);
    if (!translator) {
      return answer({ error: "Not signed in." }, 403);
    }
    const name = address.pathname.slice(TRANSLATIONS_PATH.length);
    if (request.method === "GET" && name === "sign-in") {
      return returnToPage(address);
    }
    if (request.method === "GET" && CHAPTER_PATTERN.test(name)) {
      return readChapter(environment.DATABASE, translator, name);
    }
    if (request.method === "PUT" && SENTENCE_PATTERN.test(name)) {
      return saveSentence(environment.DATABASE, translator, name, request);
    }
    if (request.method === "GET" && name === "words") {
      return readWords(environment.DATABASE, translator);
    }
    const word = name.match(WORDS_PATTERN);
    if (request.method === "PUT" && word) {
      return saveWord(environment.DATABASE, translator, word[1], request);
    }
    return answer({ error: "Not found." }, 404);
  },
};
