"use strict";

const slides = [
  {
    slug: "shelf-store",
    title: "Shelf Store",
    description: "A stationery shelf, a search, and a basket.",
    alt: "Shelf Store stationery catalogue and basket interface",
  },
  {
    slug: "weather-window",
    title: "Weather Window",
    description: "A little window into the weather, anywhere.",
    alt: "Weather Window showing the Lagos forecast",
  },
  {
    slug: "three-in-a-row",
    title: "Three in a Row",
    description: "Nine squares. Two players. One more round.",
    alt: "Three in a Row tic-tac-toe game",
  },
];

// The preview moves only when asked, so nothing shifts while someone is reading.
let currentSlide = 0;
function showSlide(index) {
  currentSlide = (index + slides.length) % slides.length;
  const slide = slides[currentSlide];
  const image = document.querySelector("#hero-image");
  image.src = `assets/${slide.slug}.png`;
  image.alt = slide.alt;
  document.querySelector("#slide-position").textContent =
    `${currentSlide + 1} / ${slides.length}`;
  document.querySelector("#preview-address").textContent =
    `${slide.slug} / index.html`;
  document.querySelector("#slide-title").textContent = slide.title;
  document.querySelector("#slide-description").textContent = slide.description;
  document.querySelector("#slide-source").href =
    `https://github.com/kaisee-hub/${slide.slug}`;
}
document
  .querySelector("#previous-slide")
  .addEventListener("click", () => showSlide(currentSlide - 1));
document
  .querySelector("#next-slide")
  .addEventListener("click", () => showSlide(currentSlide + 1));

const themeButton = document.querySelector("#theme-toggle");
function setTheme(theme) {
  document.documentElement.dataset.theme = theme;
  const dark = theme === "dark";
  themeButton.setAttribute("aria-pressed", String(dark));
  themeButton.setAttribute(
    "aria-label",
    `Switch to ${dark ? "light" : "dark"} theme`,
  );
  document.querySelector("#theme-label").textContent = dark ? "Light" : "Dark";
  document.querySelector('meta[name="theme-color"]').content = dark
    ? "#1d221e"
    : "#f7f7f2";
}
let savedTheme;
try {
  savedTheme = localStorage.getItem("diamond-theme");
} catch {}
setTheme(
  savedTheme === "dark" || savedTheme === "light"
    ? savedTheme
    : window.matchMedia("(prefers-color-scheme: dark)").matches
      ? "dark"
      : "light",
);
themeButton.addEventListener("click", () => {
  const theme =
    document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  setTheme(theme);
  try {
    localStorage.setItem("diamond-theme", theme);
  } catch {}
});

const projects = [...document.querySelectorAll(".project")];
document.querySelectorAll("[data-filter]").forEach((button) => {
  button.addEventListener("click", () => {
    const category = button.dataset.filter;
    document
      .querySelectorAll("[data-filter]")
      .forEach((item) =>
        item.setAttribute("aria-pressed", String(item === button)),
      );
    projects.forEach((project) => {
      project.hidden =
        category !== "all" && project.dataset.category !== category;
    });
    const count = projects.filter((project) => !project.hidden).length;
    document.querySelector("#filter-count").textContent =
      `${count} project${count === 1 ? "" : "s"}`;
  });
});

const dialog = document.querySelector("#preview-dialog");
document.querySelectorAll("[data-preview]").forEach((button) => {
  button.addEventListener("click", () => {
    const project = button.closest(".project");
    const title = project.querySelector("h3").textContent;
    const source = button.querySelector("img");
    document.querySelector("#preview-title").textContent = title;
    document.querySelector("#preview-image").src = source.src;
    document.querySelector("#preview-image").alt = source.alt;
    document.querySelector("#preview-repo").href =
      project.querySelector(".project-footer a").href;
    dialog.showModal();
  });
});
document
  .querySelector("#close-preview")
  .addEventListener("click", () => dialog.close());
dialog.addEventListener("click", (event) => {
  const bounds = dialog.getBoundingClientRect();
  if (
    event.clientX < bounds.left ||
    event.clientX > bounds.right ||
    event.clientY < bounds.top ||
    event.clientY > bounds.bottom
  )
    dialog.close();
});

document.querySelector("#copy-phone").addEventListener("click", async () => {
  const status = document.querySelector("#copy-status");
  try {
    await navigator.clipboard.writeText("09021889433");
    status.textContent = "Phone number copied.";
  } catch {
    status.textContent = "Phone number: 09021889433";
  }
});
