const toggle = document.querySelector(".nav-toggle");
const nav = document.querySelector(".main-nav");
const header = document.querySelector(".site-header");

if (toggle && nav) {
  toggle.addEventListener("click", () => {
    const isOpen = nav.classList.toggle("is-open");
    toggle.setAttribute("aria-expanded", isOpen ? "true" : "false");
  });
}

const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

const revealTargets = [
  "section",
  ".section-heading",
  ".text-panel",
  ".image-panel",
  ".hero-proof",
  ".product-card",
  ".commercial-card",
  ".feature-block",
  ".process-step",
  ".market-section article",
  ".news-card",
  ".page-item",
  ".contact-form",
  ".careers-form",
  ".newsletter-section form",
].join(",");

document.querySelectorAll(revealTargets).forEach((element, index) => {
  element.classList.add("reveal-on-scroll");
  element.style.setProperty("--reveal-delay", `${Math.min(index % 7, 6) * 55}ms`);
});

document.querySelectorAll(".stats-grid, .product-grid, .commercial-grid, .process-grid, .news-grid, .page-items").forEach((grid) => {
  Array.from(grid.children).forEach((child, index) => {
    child.style.setProperty("--reveal-delay", `${index * 80}ms`);
  });
});

if (!prefersReducedMotion) {
  const revealObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          revealObserver.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.16, rootMargin: "0px 0px -8% 0px" }
  );

  document.querySelectorAll(".reveal-on-scroll").forEach((element) => revealObserver.observe(element));

  const counterObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        const value = entry.target.textContent.trim();
        const match = value.match(/^(\+?)(\d+)(.*)$/);
        if (!match) {
          counterObserver.unobserve(entry.target);
          return;
        }

        const prefix = match[1] || "";
        const target = Number(match[2]);
        const suffix = match[3] || "";
        const duration = 1200;
        const start = performance.now();

        const tick = (now) => {
          const progress = Math.min((now - start) / duration, 1);
          const eased = 1 - Math.pow(1 - progress, 3);
          entry.target.textContent = `${prefix}${Math.round(target * eased)}${suffix}`;
          if (progress < 1) requestAnimationFrame(tick);
        };

        requestAnimationFrame(tick);
        counterObserver.unobserve(entry.target);
      });
    },
    { threshold: 0.55 }
  );

  document.querySelectorAll(".stat-item strong").forEach((counter) => counterObserver.observe(counter));

  let ticking = false;
  const parallaxTargets = document.querySelectorAll(".hero, .page-hero, .image-panel img, .feature-block img, .commercial-card img");

  const updateScrollEffects = () => {
    const scrollY = window.scrollY;

    if (header) {
      header.classList.toggle("solid", scrollY > 44 || document.body.classList.contains("content-page"));
    }

    parallaxTargets.forEach((element) => {
      const rect = element.getBoundingClientRect();
      const viewport = window.innerHeight || 1;
      if (rect.bottom < 0 || rect.top > viewport) return;
      const progress = (rect.top + rect.height / 2 - viewport / 2) / viewport;
      element.style.setProperty("--parallax-y", `${progress * -18}px`);
    });

    ticking = false;
  };

  const onScroll = () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(updateScrollEffects);
  };

  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  updateScrollEffects();
} else {
  document.querySelectorAll(".reveal-on-scroll").forEach((element) => element.classList.add("is-visible"));
}
