# Repair brief — potential-energy

Generated from the deterministic gate `project/tools/check_status_labels.py`.

### Cards without a status label (8 of 15)

* card 3 — `$$U(\vec r) \equiv -\int_{\vec r_0}^{\vec r}\vec F(\vec r')\cdot d\vec r' \quad\text{(Q6)} \qquad \Delta U = -\int_1^2 \`
* card 6 — `$$E = K + U \quad\text{(Q16)} \qquad K_2 + U_2 = K_1 + U_1 \quad\text{(Q17)}$$`
* card 8 — `$$F_x = -\frac{\mathrm{d}U}{\mathrm{d}x} \quad\text{(Q21)} \qquad \vec F = -\nabla U \quad\text{(Q22, Q31)} \qquad F_x =`
* card 10 — `$$v = \sqrt{2g\,\Delta y_{\text{drop}}} \quad\text{(Q26)} \qquad v = \sqrt{v_0^2 + 2g(y_0-y)}$$`
* card 11 — `$$v_2 = \sqrt{2gR(1-\cos\theta)} \quad\text{(Q27)} \qquad T = mg(3 - 2\cos\theta) \quad\text{(Q28)}$$`
* card 12 — `$$d = \frac{mg}{k}\left(1 + \sqrt{1 + \frac{2kh}{mg}}\right) \quad\text{(Q29)} \qquad \text{from}\quad kd^2 - 2mg\,d - 2`
* card 13 — `$$k = \frac{2mgH}{L^{2}} \quad\text{(Q30)} \qquad v_B = \sqrt{2g\,\Delta h_{\text{free}}}$$`
* card 15 — `$$E_v = mgh - \tfrac12 mv^2 \quad\text{(Q32)} \qquad W_{\text{wind}} = \Delta K + \Delta U = \tfrac12 m(v_2^2 - v_1^2) +`

## Status-label gaps (contract: `project/docs/CONVENTIONS.md` §5)

`project/tools/check_status_labels.py --slug <slug>` reports the equation
cards below as carrying **no** status classification. Every equation must be
identifiable as one of: a fundamental law, a derived formula under stated
assumptions, an approximation valid only in a regime, a mathematical identity
used in a derivation, or a definition.

For each card: read the topic brief `project/docs/topics/<slug>.md` (its
equation catalogue names the status of every equation), then insert
`<p><strong>Status:</strong> LABEL (reason).</p>` as the **FIRST child** of
the card's `<div class="f-meta">` block.

* Never re-label a card that already has a status.
* Use the label wording the brief uses for that equation. The dialects in use
  are, for example, `\textbf{FUNDAMENTAL LAW}`, `**FUNDAMENTAL LAW**`,
  `[\text{DEFINITION}]`, `[\text{DEFINITION / DERIVED FORMULA UNDER ASSUMPTIONS}]`,
  `\text{[FUNDAMENTAL LAW: ...]}` and a table column reading
  `— (fundamental law)` / `— (definition)` / `— (mathematical identity)` /
  `— (empirical law)`. Match the dialect of THIS brief, not another topic's.
* Verify with
  `cd /Users/ayushman/02-Resources/Physics && .venv/bin/python -I project/tools/check_status_labels.py --slug <slug>`
  and report the final `gaps` count (it must be 0).
