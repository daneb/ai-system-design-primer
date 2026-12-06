// Flashcards: one button to open or close every card in a section.
document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll(".asdp-cards").forEach(function (deck) {
    var cards = deck.querySelectorAll("details.asdp-card");
    if (!cards.length) return;
    var button = document.createElement("button");
    button.type = "button";
    button.className = "md-button asdp-cards__toggle";
    var sync = function () {
      var open = Array.prototype.every.call(cards, function (c) { return c.open; });
      button.textContent = open ? "Hide all answers" : "Show all answers";
      button.setAttribute("aria-pressed", open ? "true" : "false");
      return open;
    };
    button.addEventListener("click", function () {
      var open = !sync();
      cards.forEach(function (c) { c.open = open; });
      sync();
    });
    cards.forEach(function (c) { c.addEventListener("toggle", sync); });
    sync();
    deck.parentNode.insertBefore(button, deck);
  });
});

// Diagrams: click to see one at full size; click again or press Escape to close.
document.addEventListener("DOMContentLoaded", function () {
  if (typeof HTMLDialogElement !== "function") return;
  var dialog = document.createElement("dialog");
  dialog.className = "asdp-zoom";
  dialog.setAttribute("aria-label", "Diagram at full size");
  var big = document.createElement("img");
  dialog.appendChild(big);
  dialog.addEventListener("click", function () { dialog.close(); });
  document.body.appendChild(dialog);
  document.querySelectorAll('.md-typeset p > img[src$=".svg"], .md-typeset picture img').forEach(function (img) {
    if (img.closest("a")) return;
    img.setAttribute("tabindex", "0");
    img.setAttribute("role", "button");
    img.title = "Show at full size";
    var open = function () {
      big.src = img.currentSrc || img.src;
      big.alt = img.alt;
      dialog.showModal();
    };
    img.addEventListener("click", open);
    img.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(); }
    });
  });
});
