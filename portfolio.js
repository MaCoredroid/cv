const search = document.querySelector("#search");
const filters = [...document.querySelectorAll("[data-filter]")];
const cards = [...document.querySelectorAll(".work-card")];
const sections = [...document.querySelectorAll(".section:has(.work-card)")];
const count = document.querySelector("#result-count");
let category = "all";

function updatePortfolio() {
  const terms = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  let visible = 0;
  for (const card of cards) {
    const matchesCategory =
      category === "all" || card.dataset.category === category;
    const matchesText = terms.every((term) =>
      card.textContent.toLowerCase().includes(term),
    );
    card.hidden = !(matchesCategory && matchesText);
    if (!card.hidden) visible += 1;
  }
  for (const section of sections) {
    section.hidden = !section.querySelector(".work-card:not([hidden])");
  }
  count.textContent =
    terms.length || category !== "all"
      ? `${visible} of ${cards.length} entries${visible ? "" : " — try a different term or filter"}`
      : "";
}

for (const filter of filters) {
  filter.addEventListener("click", () => {
    category = filter.dataset.filter;
    for (const button of filters)
      button.setAttribute("aria-pressed", String(button === filter));
    updatePortfolio();
  });
}
search.addEventListener("input", updatePortfolio);
// Section links clear active filters so navigation works even after a narrow search.
for (const link of document.querySelectorAll('a[href^="#"]')) {
  link.addEventListener("click", () => {
    if (category !== "all" || search.value) {
      category = "all";
      search.value = "";
      for (const filter of filters)
        filter.setAttribute(
          "aria-pressed",
          String(filter.dataset.filter === "all"),
        );
      updatePortfolio();
    }
  });
}
