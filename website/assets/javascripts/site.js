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
