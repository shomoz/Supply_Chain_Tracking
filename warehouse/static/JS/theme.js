(function () {
  "use strict";

  var STORAGE_KEY = "theme";
  var root = document.documentElement;

  /* ---------- Theme switcher ---------- */

  function getSaved() {
    try { return localStorage.getItem(STORAGE_KEY) || "auto"; }
    catch (e) { return "auto"; }
  }

  function applyTheme(theme) {
    if (theme === "light" || theme === "dark") {
      root.setAttribute("data-theme", theme);
    } else {
      root.removeAttribute("data-theme");   // auto: follow the OS setting
    }

    var buttons = document.querySelectorAll(".theme-btn");
    for (var i = 0; i < buttons.length; i++) {
      var active = buttons[i].getAttribute("data-theme") === theme;
      buttons[i].setAttribute("aria-pressed", active ? "true" : "false");
    }
  }

  // Apply immediately (script is in <head>) so the page doesn't flash
  applyTheme(getSaved());

  function initThemeButtons() {
    applyTheme(getSaved());   // buttons exist now, so mark the active one

    var buttons = document.querySelectorAll(".theme-btn");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener("click", function () {
        var theme = this.getAttribute("data-theme");
        try { localStorage.setItem(STORAGE_KEY, theme); } catch (e) {}
        applyTheme(theme);
      });
    }
  }

  /* ---------- Search form ---------- */

  function initSearchForm() {
    var form = document.getElementById("search-form");
    var input = document.getElementById("tracking_id") || document.getElementById("Order_id");
    var errorBox = document.getElementById("client-error");
    var searchBtn = document.getElementById("search-btn");
    var clearBtn = document.getElementById("clear-btn");

    if (!form || !input) return;   // not a search page

    var originalLabel = searchBtn ? searchBtn.textContent : "";

    function showError(msg) {
      errorBox.textContent = msg;
      errorBox.hidden = false;
      input.classList.add("invalid");
      input.setAttribute("aria-invalid", "true");
    }

    function clearError() {
      errorBox.textContent = "";
      errorBox.hidden = true;
      input.classList.remove("invalid");
      input.removeAttribute("aria-invalid");
    }

    form.addEventListener("submit", function (e) {
      var value = input.value.trim();
      input.value = value;

      if (!value) {
        e.preventDefault();
        showError("Please enter a tracking ID.");
        input.focus();
        return;
      }

      clearError();
      if (searchBtn) {
        searchBtn.disabled = true;
        searchBtn.textContent = "Please wait...";
      }
    });

    input.addEventListener("input", clearError);

    clearBtn.addEventListener("click", function () {
      input.value = "";
      clearError();
      var old = document.querySelectorAll(".result, .errornote, .successnote");
      for (var i = 0; i < old.length; i++) old[i].remove();
      input.focus();
    });

    // Re-enable the button when returning via the Back button
    window.addEventListener("pageshow", function () {
      if (searchBtn) {
        searchBtn.disabled = false;
        searchBtn.textContent = originalLabel;
      }
    });
  }

  /* ---------- Init ---------- */

  document.addEventListener("DOMContentLoaded", function () {
    initThemeButtons();
    initSearchForm();
  });
})();