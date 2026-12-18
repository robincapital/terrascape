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

  // Request form: opens the visitor's email app with the details filled in.
  // Swap for a form service (e.g. Formspree) once the business email is confirmed.
  const TO = $("cEmail").textContent.trim();
  $("request").addEventListener("submit", e => {
    e.preventDefault();
    const f = e.target;
    if (!$("fName").value.trim() || !$("fEmail").value.trim()) { (!$("fName").value.trim() ? $("fName") : $("fEmail")).focus(); return; }
    const body = [["Name", "fName"], ["Organization", "fOrg"], ["Email", "fEmail"], ["Phone", "fPhone"], ["Client type", "fType"], ["Service", "fSvc"], ["Property and scope", "fMsg"]]
      .map(([k, id]) => `${k}: ${$(id).value}`).join("\n");
    location.href = `mailto:${TO}?subject=${encodeURIComponent("Meeting request: " + $("fSvc").value)}&body=${encodeURIComponent(body)}`;
    let s = $("sent");
    if (!s) { s = document.createElement("p"); s.id = "sent"; f.appendChild(s); }
    s.textContent = `Your email app should open with this request addressed to ${TO}. If it doesn't, email us there directly.`;
  });

  $("yr").textContent = new Date().getFullYear();

}
