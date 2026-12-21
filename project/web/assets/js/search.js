/* ==========================================================================
   DTU 10060 Physics — site-wide search
   Vanilla ES2019. No build step, no external runtime dependencies.
   Loads search-index.json (2,581 records covering topics, exercises,
   formulas, calculators, simulations, tools, notebooks, exams, hard
   questions, knowledge-graph nodes, cheatsheets, quick recaps and the
   glossary) and searches all of it.
   Global namespace: window.PhysicsSearch
   ========================================================================== */
(function (global) {
  "use strict";

  var MAX_RESULTS = 50;
  var INITIAL_RESULTS = 12;
  var DEBOUNCE_MS = 120;

  // Relative weight of each searchable field. A match in the title ranks
  // above a match in tags, which ranks above subtitle, which ranks above body.
  // Formula matches on the equation itself and on the plain-English
  // explanation rank just below the title, so searching for a law name or a
  // phrase like "closed path" finds the right formula.
  var FIELD_WEIGHT = { title: 4, tags: 3, equation: 3, subtitle: 2, explanation: 1, terms: 1, body: 1 };

  // Rough display order when scores tie.
  var TYPE_ORDER = {
    topic: 0, exercise: 1, hard_question: 2, section: 3, formula: 4,
    calculator: 5, simulation: 6, tool: 7, notebook: 8, exam: 9, exam_mode: 10,
    graph_node: 11, cheatsheet: 12, quick_recap: 13, glossary: 14
  };

  // Search scopes for exam-focused navigation. null = every type.
  var SCOPE_TYPES = {
    all: null,
    exams: { exam_mode: 1, exam: 1, cheatsheet: 1, formula: 1, hard_question: 1 },
    cheatsheets: { cheatsheet: 1 },
    formulas: { formula: 1 },
    hard: { hard_question: 1 }
  };

  function esc(s) {
    var MAP = {};
    MAP["&"] = "&amp;";
    MAP["<"] = "&lt;";
    MAP[">"] = "&gt;";
    MAP["\""] = "&quot;";
    MAP["'"] = "&#39;";
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return MAP[c]; });
  }
  function escReg(s) {
    return String(s).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
  }

  function tokenize(q) {
    return String(q || "").trim().split(/\s+/).filter(Boolean).map(function (t) {
      return t.toLowerCase();
    });
  }

  var PhysicsSearch = {
    index: null,
    ready: false,
    input: null,
    resultsEl: null,
    countEl: null,
    showMoreEl: null,
    results: [],
    showing: 0,
    focusedIndex: -1,
    debounceTimer: null,
    _currentTokens: [],
    scope: "all",
    _examCards: null,

    /** Initialise the search UI.
     *  opts.input / opts.results / opts.count / opts.showMore : DOM elements
     *  opts.indexUrl : URL of search-index.json (default "search-index.json") */
    init: function (opts) {
      opts = opts || {};
      this.input = opts.input || document.getElementById("search-input");
      this.resultsEl = opts.results || document.getElementById("search-results");
      this.countEl = opts.count || document.getElementById("search-count");
      this.showMoreEl = opts.showMore || document.getElementById("search-show-more");

      this._bindEvents();
      this._bindScopeChips();
      this._loadIndex(opts.indexUrl || "search-index.json");

      var self = this;

      // Initial scope from ?scope= in the URL.
      var initScope = this._urlParam("scope");
      if (initScope && Object.prototype.hasOwnProperty.call(SCOPE_TYPES, initScope)) {
        this.scope = initScope;
        var chips = document.querySelectorAll(".scope-chip");
        chips.forEach(function (c) {
          c.classList.toggle("scope-on", c.getAttribute("data-scope") === initScope);
        });
      }

      // ⌘K / Ctrl+K opens the search input focus.
      global.addEventListener("keydown", function (e) {
        if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
          var t = global.document.activeElement;
          if (t && (t.isContentEditable || /^(input|textarea|select)$/i.test(t.tagName))) return;
          e.preventDefault();
          self.input.focus();
        }
      });

      // '/' focuses the input when not already typing in a field.
      global.addEventListener("keydown", function (e) {
        if (e.key === "/" && !e.metaKey && !e.ctrlKey && !e.altKey) {
          var t = global.document.activeElement;
          if (!(t && (t.isContentEditable || /^(input|textarea|select)$/i.test(t.tagName)))) {
            e.preventDefault();
            self.input.focus();
          }
        }
      });
    },

    _bindEvents: function () {
      var self = this;
      this.input.addEventListener("input", function () {
        if (self.debounceTimer) clearTimeout(self.debounceTimer);
        self.debounceTimer = setTimeout(function () {
          self.debounceTimer = null;
          self._onInput();
        }, DEBOUNCE_MS);
      });
      this.input.addEventListener("keydown", function (e) {
        if (e.key === "ArrowDown") { e.preventDefault(); self._moveFocus(1); }
        else if (e.key === "ArrowUp") { e.preventDefault(); self._moveFocus(-1); }
        else if (e.key === "Enter") { e.preventDefault(); self._openFocused(); }
        else if (e.key === "Escape") {
          self.input.value = "";
          self._onInput();
        }
      });
      if (this.showMoreEl) {
        this.showMoreEl.addEventListener("click", function (e) {
          e.preventDefault();
          self.showing = Math.min(self.showing + INITIAL_RESULTS, self.results.length);
          self._render();
        });
      }
      // Query from ?q=
      var q = this._urlParam("q");
      if (q) { this.input.value = q; this._onInput(); }
    },

    // Bind the scope filter chips so the user can narrow results to
    // exam-relevant content, cheatsheets, formulas or hard questions.
    _bindScopeChips: function () {
      var self = this;
      var chips = document.querySelectorAll(".scope-chip");
      chips.forEach(function (c) {
        c.addEventListener("click", function (e) {
          e.preventDefault();
          self.scope = c.getAttribute("data-scope") || "all";
          chips.forEach(function (ch) {
            ch.classList.toggle("scope-on", ch === c);
          });
          self.showing = INITIAL_RESULTS;
          self._render();
        });
      });
    },

    // Build a map topic-slug -> exam-card record so topic results can link
    // straight to their exam card in Exam mode.
    _buildExamCards: function () {
      this._examCards = {};
      var self = this;
      this.index.forEach(function (it) {
        if (it.type === "exam_mode" && it.topic) {
          self._examCards[it.topic] = {
            url: it.url,
            anchor: it.anchor,
            title: it.title
          };
        }
      });
    },

    // Return the exam-card record for a topic slug, or null.
    _examCardFor: function (topic) {
      return this._examCards && this._examCards[topic] || null;
    },

    _loadIndex: function (url) {
      var self = this;
      fetch(url, { cache: "no-cache" }).then(function (r) {
        if (!r.ok) throw new Error("search index: " + r.status);
        return r.json();
      }).then(function (d) {
        self.index = d.items || [];
        self.ready = true;
        self._buildExamCards();
        if (self.input.value) self._onInput();
        else self._render();
      }).catch(function (e) {
        if (self.resultsEl) {
          if (global.location && global.location.protocol === "file:") {
            self.resultsEl.innerHTML = '<div class="search-error">Search needs a local web server ' +
              'because its index is loaded with <code>fetch</code>. For offline use, open ' +
              '<a href="exam-mode/index.html">Exam mode</a> — the Exam Day Kit and all topic ' +
              'exam cards work directly from <code>file://</code>.</div>';
          } else {
            self.resultsEl.innerHTML = '<div class="search-error">Could not load the search index.</div>';
          }
        }
        if (self.countEl) self.countEl.textContent = "";
        console.error("[PhysicsSearch] " + e);
      });
    },

    _urlParam: function (name) {
      var m = location.search.match(new RegExp("[?&]" + escReg(name) + "=([^&]*)"));
      return m ? decodeURIComponent(m[1].replace(/\+/g, " ")) : "";
    },

    _setUrl: function (q) {
      try {
        var params = [];
        if (q) params.push("q=" + encodeURIComponent(q));
        if (this.scope && this.scope !== "all") params.push("scope=" + encodeURIComponent(this.scope));
        var url = location.pathname + (params.length ? "?" + params.join("&") : "");
        history.replaceState(null, document.title, url);
      } catch (e) { /* ignore */ }
    },

    // Concatenate all searchable fields, lowercased.
    _text: function (it) {
      var parts = [];
      parts.push(it.title || "");
      parts.push((it.tags || []).join(" "));
      parts.push(it.subtitle || "");
      parts.push(it.equation || "");
      parts.push(it.explanation || "");
      parts.push((it.terms || []).join(" "));
      parts.push(it.body || "");
      return parts.join(" ").toLowerCase();
    },

    // Individual field texts, lowercased, used for scoring.
    _fields: function (it) {
      return {
        title: (it.title || "").toLowerCase(),
        tags: (it.tags || []).join(" ").toLowerCase(),
        equation: (it.equation || "").toLowerCase(),
        subtitle: (it.subtitle || "").toLowerCase(),
        explanation: (it.explanation || "").toLowerCase(),
        terms: (it.terms || []).join(" ").toLowerCase(),
        body: (it.body || "").toLowerCase()
      };
    },

    // AND-match every token against the record. The last token may also match
    // as a prefix. Returns { score } or null when no match.
    _match: function (it, tokens) {
      var fields = this._fields(it);
      var score = 0;
      for (var i = 0; i < tokens.length; i++) {
        var tok = tokens[i];
        var last = (i === tokens.length - 1);
        var best = 0;
        for (var k in FIELD_WEIGHT) {
          var text = fields[k] || "";
          var ok = false;
          if (last) ok = (text.indexOf(tok) !== -1) || (text.slice(0, tok.length) === tok);
          else ok = (text.indexOf(tok) !== -1);
          if (ok) best = Math.max(best, FIELD_WEIGHT[k]);
        }
        if (best === 0) return null;
        score += best;
      }
      return { score: score };
    },

    _search: function (q) {
      var tokens = tokenize(q);
      if (!tokens.length) return [];
      var results = [];
      var self = this;
      this.index.forEach(function (it) {
        var m = self._match(it, tokens);
        if (m) results.push({ item: it, score: m.score });
      });
      results.sort(function (a, b) {
        if (b.score !== a.score) return b.score - a.score;
        var ta = TYPE_ORDER[a.item.type] || 99;
        var tb = TYPE_ORDER[b.item.type] || 99;
        if (ta !== tb) return ta - tb;
        var sa = (a.item.title || "").toLowerCase();
        var sb = (b.item.title || "").toLowerCase();
        return sa < sb ? -1 : sa > sb ? 1 : 0;
      });
      this._currentTokens = tokens;
      return results;
    },

    // Wrap every occurrence of any token in `text` with <mark>. Spans are
    // merged so overlapping matches nest correctly.
    _highlightSpans: function (text, tokens) {
      var lower = String(text).toLowerCase();
      var spans = [];
      tokens.forEach(function (tok) {
        var pos = 0;
        while ((pos = lower.indexOf(tok, pos)) !== -1) {
          spans.push([pos, pos + tok.length]);
          pos += 1;
        }
      });
      if (!spans.length) return esc(text);
      spans.sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; });
      var merged = [];
      spans.forEach(function (s) {
        var last = merged[merged.length - 1];
        if (last && s[0] <= last[1]) { if (s[1] > last[1]) last[1] = s[1]; }
        else merged.push([s[0], s[1]]);
      });
      var out = [];
      var cursor = 0;
      merged.forEach(function (s) {
        out.push(esc(String(text).slice(cursor, s[0])));
        out.push("<mark>" + esc(String(text).slice(s[0], s[1])) + "</mark>");
        cursor = s[1];
      });
      out.push(esc(String(text).slice(cursor)));
      return out.join("");
    },

    // Snippet: a window of body text around the first matched token, with
    // tokens highlighted. Falls back to the title when body is empty.
    _snippet: function (it) {
      var text = it.body || it.title || "";
      var lower = text.toLowerCase();
      var idx = -1;
      var tok = this._currentTokens[this._currentTokens.length - 1];
      if (tok) idx = lower.indexOf(tok);
      if (idx === -1 && this._currentTokens.length > 1) {
        idx = lower.indexOf(this._currentTokens[0]);
      }
      if (idx === -1) idx = 0;
      var start = Math.max(0, idx - 120);
      var end = Math.min(text.length, idx + 260);
      var snip = String(text).slice(start, end);
      snip = this._highlightSpans(snip, this._currentTokens);
      if (start > 0) snip = "…" + snip;
      if (end < text.length) snip = snip + "…";
      return snip;
    },

    // Typeset LaTeX equation blocks in the results with KaTeX, falling back to
    // the raw equation source when a command cannot be rendered.
    _typesetMath: function () {
      if (!global.katex || !this.resultsEl) return;
      try {
        this.resultsEl.querySelectorAll(".search-eq").forEach(function (el) {
          var tex = el.textContent
            .replace(/^\s*\$\$?\s*/, "")
            .replace(/\s*\$\$?\s*$/, "");
          if (!tex) return;
          global.katex.render(tex, el, { throwOnError: false });
        });
      } catch (e) {
        // Math typesetting is optional; the raw equation stays readable.
      }
    },

    _renderItem: function (res) {
      var it = res.item;
      var url = it.url + (it.anchor ? "#" + it.anchor : "");
      var typeLabel = { cheatsheet: "Cheatsheet", quick_recap: "Quick recap", glossary: "Glossary", exam_mode: "Exam mode" }[it.type] ||
        String(it.type || "").replace(/_/g, " ").replace(/\b\w/g, function (c) { return c.toUpperCase(); });
      var level = it.level ? (' <span class="search-level search-level-' + esc(it.level) +
        '">' + esc(it.level) + '</span>') : '';
      var titleHtml = this._highlightSpans(it.title || "(untitled)", this._currentTokens);
      var subtitle = it.subtitle ? ('<div class="search-sub">' + esc(it.subtitle) + '</div>') : '';
      var topic = it.topic ? ('<div class="search-topic">' + esc(it.topic) + '</div>') : '';
      var meta = it.meta || {};
      var priorityHtml = meta.priority ? (' <span class="search-priority search-priority-' +
        esc(String(meta.priority).toLowerCase()) + '">' + esc(meta.priority) + '</span>') : '';
      var examRelHtml = meta.exam_relevance ? ('<div class="search-examrel">' +
        esc(meta.exam_relevance) + '</div>') : '';
      var examCardHtml = "";
      if (it.type === "topic") {
        var card = this._examCardFor(it.topic);
        if (card) {
          var cardUrl = card.url + (card.anchor ? "#" + card.anchor : "");
          examCardHtml = '<div class="search-examcard"><a href="' + esc(cardUrl) +
            '" class="search-examcard-link">📋 Jump to exam card — ' + esc(card.title) + '</a></div>';
        }
      }
      var mathHtml = "";
      if (it.type === "formula" && it.equation) {
        mathHtml = '<code class="search-eq">' + esc(it.equation) + '</code>';
      }
      var explHtml = it.explanation ? ('<div class="search-expl">' + esc(it.explanation) + '</div>') : '';
      var snippetHtml = "";
      if (it.body && String(it.body).trim()) {
        snippetHtml = '<div class="search-snip">' + this._snippet(it) + '</div>';
      }
      return '<a class="search-result" href="' + esc(url) + '" tabindex="0" aria-label="' +
        esc(it.title || "") + ', ' + esc(typeLabel) + '">' +
        '<span class="search-type">' + esc(typeLabel) + '</span>' + level + priorityHtml +
        '<h3>' + titleHtml + '</h3>' + subtitle + topic + examRelHtml + mathHtml + explHtml + snippetHtml +
        examCardHtml + '</a>';
    },

    _render: function () {
      var self = this;
      if (!this.resultsEl) return;
      if (!this.ready) {
        this.resultsEl.innerHTML = '<div class="search-empty">Loading index…</div>';
        if (this.countEl) this.countEl.textContent = "";
        return;
      }
      var q = this.input ? this.input.value : "";
      var tokens = tokenize(q);
      this.results = tokens.length ? this._search(q) : [];
      // Apply the current scope filter (exams & revision, cheatsheets, ...).
      if (this.scope && this.scope !== "all") {
        var allowed = SCOPE_TYPES[this.scope];
        if (allowed) {
          this.results = this.results.filter(function (r) {
            return !!allowed[r.item.type];
          });
        }
      }
      this.showing = Math.min(INITIAL_RESULTS, this.results.length);
      this.focusedIndex = -1;

      if (this.countEl) {
        this.countEl.textContent = this.results.length + " result" +
          (this.results.length === 1 ? "" : "s") + " for " + esc(q);
      }
      this._setUrl(q);

      if (!tokens.length) {
        this.resultsEl.innerHTML = '<div class="search-empty">Type a keyword to search the whole site (topics, exercises, formulas, calculators, simulations, tools, notebooks, exams, hard questions, cheatsheets, quick recaps, glossary).</div>';
        if (this.showMoreEl) this.showMoreEl.style.display = "none";
        return;
      }
      if (this.results.length === 0) {
        this.resultsEl.innerHTML = '<div class="search-empty">No results match "<span>' +
          esc(q) + '</span>". Try different keywords.</div>';
        if (this.showMoreEl) this.showMoreEl.style.display = "none";
        return;
      }

      var shown = this.results.slice(0, this.showing);
      var html = shown.map(function (r) { return self._renderItem(r); }).join("");
      this.resultsEl.innerHTML = html;
      self._typesetMath();
      if (this.showMoreEl) {
        this.showMoreEl.style.display = (this.showing < this.results.length) ? "inline-block" : "none";
        this.showMoreEl.textContent = "Show more (" + (this.results.length - this.showing) + " more)";
      }
      this._updateFocus();
    },

    _onInput: function () {
      this.showing = INITIAL_RESULTS;
      this._render();
    },

    _moveFocus: function (dir) {
      var links = this.resultsEl ? this.resultsEl.querySelectorAll(".search-result") : [];
      if (!links.length) return;
      this.focusedIndex = (this.focusedIndex + dir + links.length) % links.length;
      this._updateFocus();
    },

    _updateFocus: function () {
      var links = this.resultsEl ? this.resultsEl.querySelectorAll(".search-result") : [];
      links.forEach(function (el, i) {
        el.classList.toggle("focused", i === this.focusedIndex);
      }, this);
      if (this.focusedIndex >= 0) links[this.focusedIndex].focus();
    },

    _openFocused: function () {
      var links = this.resultsEl ? this.resultsEl.querySelectorAll(".search-result.focused") : [];
      if (links.length) links[0].click();
      else {
        var first = this.resultsEl ? this.resultsEl.querySelector(".search-result") : null;
        if (first) first.click();
      }
    },

    /** Public API: run a query programmatically and return the ranked results. */
    search: function (q) {
      return this._search(q).map(function (r) { return r.item; });
    }
  };

  global.PhysicsSearch = PhysicsSearch;
})(window);
