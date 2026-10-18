(function () {
  var root = document.documentElement;
  var KEY = 'theme';

  function getTheme() {
    try { return localStorage.getItem(KEY) || 'auto'; }
    catch (e) { return 'auto'; }
  }

  function applyTheme(theme) {
    if (theme === 'auto') {
      root.removeAttribute('data-theme');
    } else {
      root.setAttribute('data-theme', theme);
    }
  }

  function markActive(theme) {
    var buttons = document.querySelectorAll('.theme-btn');
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].setAttribute('aria-pressed', buttons[i].dataset.theme === theme);
    }
  }

  function setTheme(theme) {
    try { localStorage.setItem(KEY, theme); } catch (e) {}
    applyTheme(theme);
    markActive(theme);
  }

  // Runs immediately (script is in <head>) so the page doesn't flash the wrong theme
  applyTheme(getTheme());

  document.addEventListener('DOMContentLoaded', function () {
    markActive(getTheme());
    var buttons = document.querySelectorAll('.theme-btn');
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].addEventListener('click', function () {
        setTheme(this.dataset.theme);
      });
    }
  });
})();