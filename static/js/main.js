// Expand experience cards
function toggleDetails(card) {
  card.classList.toggle("active");
}

// KPI hover effect
document.querySelectorAll(".kpi-card").forEach(card => {
  card.addEventListener("mouseenter", () => {
    card.style.borderColor = "#6366f1"; // Indigo glow
    card.style.boxShadow = "0 0 15px rgba(99, 102, 241, 0.4)";
  });

  card.addEventListener("mouseleave", () => {
    card.style.borderColor = "";
    card.style.boxShadow = "";
  });
});

// Scroll reveal animation
document.addEventListener("scroll", () => {
  document.querySelectorAll(".reveal").forEach(el => {
    const rect = el.getBoundingClientRect();
    if (rect.top < window.innerHeight - 80) {
      el.classList.add("active");
    }
  });
});