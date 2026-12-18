{
  const $ = id => document.getElementById(id);

  const projects = [
    {
      title: "Clay tile roof replacement",
      blurb: "Re-roof of a multi-wing private estate. New peel-and-stick underlayment over the entire deck, clay barrel tile loaded and set course by course, with landscaping and pool courtyard protected throughout.",
      facts: [["Sector", "Residential"], ["Scope", "Roof replacement"], ["Location", "South Florida"]],
      imgs: [
        ["roof-complete-aerial.jpg", "Completed roof, aerial", "big", "After"],
        ["roof-underlayment-aerial.jpg", "Underlayment installed and tile loaded, aerial", "half", "In progress"],
        ["roof-tile-staging.jpg", "Clay tile staged on new underlayment", "half", "In progress"],
        ["roof-complete-portico.jpg", "Finished tile over the entry portico", "half", "After"],
        ["roof-complete-estate.jpg", "Finished roof over the garage wing and courtyard", "half", "After"]
      ]
    },
    {
      id: "um-landscaping",
      title: "University of Miami landscaping",
      blurb: "Landscaping on the University of Miami campus in Coral Gables. New planting beds around mature banyan trees and along campus walkways: bed preparation, dense groundcover planting and fresh mulch, finished with clean edges against the hardscape.",
      facts: [["Client", "University of Miami"], ["Sector", "Institutional"], ["Scope", "Landscape installation"], ["Location", "Coral Gables"]],
      imgs: [
        ["landscape-banyan-walkway.jpg", "New groundcover bed around banyan trees beside a walkway", "half tall", "After"],
        ["landscape-banyan-bed.jpg", "Planted and mulched bed under a mature banyan by the water", "half tall", "After"],
        ["landscape-shade-bed.jpg", "Shade planting bed along a curved walkway", "half tall", "After"],
        ["landscape-walkway-edge.jpg", "Groundcover and monstera bed edged along a paved path", "half tall", "After"]
      ]
    },
    {
      title: "The Plaza on Brickell lobby remodel",
      blurb: "Lobby remodel at The Plaza on Brickell, with June Cuadra Design: the elevator vestibule, reception and lounge, with large-format marble flooring, wood-veneer wall paneling, integrated cove lighting and bronze-finish feature elements.",
      facts: [["Sector", "Commercial"], ["Scope", "Lobby remodel"], ["Design", "June Cuadra Design"], ["Location", "Brickell, Miami"]],
      imgs: [
        ["lobby-elevators.jpg", "Elevator lobby with wood-veneer paneling and marble floor", "big", ""],
        ["lobby-lounge.jpg", "Lounge seating area", "third", ""],
        ["lobby-reception.jpg", "Reception desk with bronze feature wall", "third", ""],
        ["lobby-seating.jpg", "Seating area with full-height glazing", "third", ""]
      ]
    }
  ];
  $("projList").innerHTML = projects.map(p => `
    <article class="proj"${p.id ? ` id="${p.id}"` : ""}>
      <div>
        <h3 style="font-size:clamp(24px,2.4vw,30px)">${p.title}</h3>
        <p>${p.blurb}</p>
        <dl>${p.facts.map(([k, v]) => `<dt>${k}</dt><dd>${v}</dd>`).join("")}</dl>
      </div>
      <div class="gallery">${p.imgs.map(([f, alt, size, tag]) =>
        `<button type="button" class="${size}" data-src="assets/img/${f}" data-cap="${alt}" aria-label="Enlarge: ${alt}">
          <img src="assets/img/${f}" alt="${alt}" loading="lazy">${tag ? `<span class="tag">${tag}</span>` : ""}</button>`).join("")}
      </div>
    </article>`).join("");

  // Partner logos (monochrome). Sources in assets/partners/SOURCES.md. [name, file or null, display height px]
  const partners = [
    ["University of Miami", "university-of-miami.png", 26],
    ["Riviera Country Club", "riviera-country-club.png", 72],
    ["Fairchild Tropical Botanic Garden", "fairchild-tropical-botanic-garden.png", 46],
    ["Airbus", "airbus.png", 30],
    ["Everwood USA", "everwood-usa.png", 34],
    ["June Cuadra Design", "june-cuadra-design.png", 64],
    ["Innovative Surfaces", null]
  ];
  const partnerLinks = {"University of Miami": "#um-landscaping"};
  $("partnerList").innerHTML = partners.map(([n, f, h]) => {
    const inner = f ? `<img src="assets/partners/${f}" alt="${n}" style="height:${h}px;width:auto" loading="lazy">` : n;
    const body = partnerLinks[n] ? `<a href="${partnerLinks[n]}" title="See our work for ${n}">${inner}</a>` : inner;
    return `<li${f ? "" : ' class="word"'}>${body}</li>`;
  }).join("");

  // Lightbox
  const lb = $("lb");
  document.addEventListener("click", e => {
    const b = e.target.closest(".gallery button");
    if (!b) return;
    $("lbImg").src = b.dataset.src; $("lbImg").alt = b.dataset.cap; $("lbCap").textContent = b.dataset.cap;
    if (lb.showModal) lb.showModal();
  });
  $("lbClose").addEventListener("click", () => lb.close());
  lb.addEventListener("click", e => { if (e.target === lb) lb.close(); });

  // Request form: posts to FormSubmit (formsubmit.co), which emails the request to TO.
  // If the service fails, falls back to opening the visitor's email app.
  const TO = $("cEmail").textContent.trim();
  const fields = [["Name", "fName"], ["Organization", "fOrg"], ["Email", "fEmail"], ["Phone", "fPhone"], ["Client type", "fType"], ["Service", "fSvc"], ["Property and scope", "fMsg"]];
  $("request").addEventListener("submit", async e => {
    e.preventDefault();
    const f = e.target, btn = f.querySelector("button[type=submit],button:not([type])");
    if (!$("fName").value.trim() || !$("fEmail").value.trim()) { (!$("fName").value.trim() ? $("fName") : $("fEmail")).focus(); return; }
    if (f.querySelector("[name=_honey]").value) return;
    let s = $("sent");
    if (!s) { s = document.createElement("p"); s.id = "sent"; s.setAttribute("role", "status"); f.appendChild(s); }
    const subject = "Meeting request: " + $("fSvc").value;
    const data = Object.fromEntries(fields.map(([k, id]) => [k, $(id).value]));
    Object.assign(data, { _subject: subject, _replyto: $("fEmail").value, _template: "table", _captcha: "false" });
    if (btn) { btn.disabled = true; btn.dataset.t = btn.textContent; btn.textContent = "Sending..."; }
    try {
      const r = await fetch(`https://formsubmit.co/ajax/${TO}`, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(data) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok || String(j.success) !== "true") throw new Error(j.message || r.status);
      f.reset();
      s.textContent = "Thank you. Your request was sent, and we will reply within one business day to set up a meeting.";
    } catch (err) {
      const body = fields.map(([k, id]) => `${k}: ${$(id).value}`).join("\n");
      location.href = `mailto:${TO}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      s.innerHTML = `We couldn't send that automatically, so your email app should open with the request filled in. If it doesn't, email <a href="mailto:${TO}">${TO}</a> or call <a href="tel:+13054650909">(305) 465-0909</a>.`;
    } finally {
      if (btn) { btn.disabled = false; btn.textContent = btn.dataset.t; }
    }
  });

  $("yr").textContent = new Date().getFullYear();

}
