/**
 * Personal Portfolio — Client-side interactivity
 * Handles: mobile nav, scroll effects, filters, search, animations
 */

document.addEventListener("DOMContentLoaded", () => {
  initNavbar();
  initRevealAnimations();
  initSkillBars();
  initProjectFilters();
});

/* ---------- Navbar: scroll style + mobile toggle ---------- */
function initNavbar() {
  const navbar = document.getElementById("navbar");
  const toggle = document.getElementById("navToggle");
  const links = document.getElementById("navLinks");

  if (!navbar) return;

  const onScroll = () => {
    navbar.classList.toggle("scrolled", window.scrollY > 40);
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  if (toggle && links) {
    toggle.addEventListener("click", () => {
      const isOpen = links.classList.toggle("open");
      toggle.classList.toggle("open", isOpen);
      toggle.setAttribute("aria-expanded", String(isOpen));
    });

    // Close menu when a link is clicked (mobile)
    links.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        links.classList.remove("open");
        toggle.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
  }
}

/* ---------- Scroll reveal ---------- */
function initRevealAnimations() {
  const elements = document.querySelectorAll(".reveal");
  if (!elements.length) return;

  // Respect reduced motion preference
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    elements.forEach((el) => el.classList.add("visible"));
    return;
  }

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }
  );

  elements.forEach((el) => observer.observe(el));
}

/* ---------- Skill progress bars ---------- */
function initSkillBars() {
  const fills = document.querySelectorAll(".skill-fill");
  if (!fills.length) return;

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("animated");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.4 }
  );

  fills.forEach((fill) => observer.observe(fill));
}

/* ---------- Project search + category filter ---------- */
function initProjectFilters() {
  const grid = document.getElementById("projectsGrid");
  const searchInput = document.getElementById("projectSearch");
  const filterBar = document.getElementById("filterBar");
  const noResults = document.getElementById("noResults");

  if (!grid) return;

  const cards = Array.from(grid.querySelectorAll(".project-card"));
  let activeCategory = "All";
  let searchQuery = "";

  function applyFilters() {
    let visibleCount = 0;

    cards.forEach((card) => {
      const category = card.dataset.category || "";
      const name = card.dataset.name || "";

      const matchesCategory =
        activeCategory === "All" || category === activeCategory;
      const matchesSearch =
        !searchQuery || name.includes(searchQuery);

      const show = matchesCategory && matchesSearch;
      card.classList.toggle("hidden", !show);
      if (show) visibleCount += 1;
    });

    if (noResults) {
      noResults.hidden = visibleCount > 0;
    }
  }

  // Category filter buttons
  if (filterBar) {
    filterBar.addEventListener("click", (event) => {
      const btn = event.target.closest(".filter-btn");
      if (!btn) return;

      filterBar.querySelectorAll(".filter-btn").forEach((b) => {
        b.classList.remove("active");
      });
      btn.classList.add("active");
      activeCategory = btn.dataset.filter || "All";
      applyFilters();
    });
  }

  // Live search
  if (searchInput) {
    searchInput.addEventListener("input", () => {
      searchQuery = searchInput.value.trim().toLowerCase();
      applyFilters();
    });
  }
}
