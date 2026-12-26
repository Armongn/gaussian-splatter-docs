// The download button: GitHub is asked for the latest release as the page opens, for its version and the size of its file.
// GitHub silent, the button still leads to the latest file.
(function () {
  function fill() {
    var boxes = document.querySelectorAll(".app-dl");
    if (!boxes.length) return;
    fetch("https://api.github.com/repos/Armongn/gaussian-splatter-docs/releases/latest", { headers: { Accept: "application/vnd.github+json" } })
      .then(function (r) { return r.ok ? r.json() : null; })
      .catch(function () { return null; })
      .then(function (release) {
        var file = release && (release.assets || []).filter(function (a) { return /windows\.zip$/i.test(a.name); })[0];
        if (!file) return;
        var french = document.documentElement.lang === "fr";
        var size = (file.size / 1e9).toFixed(1), day = new Date(release.published_at).toLocaleDateString(french ? "fr-FR" : "en-GB", { day: "numeric", month: "long", year: "numeric" });
        boxes.forEach(function (box) {
          box.querySelector(".app-dl-win").href = file.browser_download_url;
          box.querySelector(".app-dl-version").textContent = "V" + release.tag_name.replace(/^v/i, "");
          box.querySelector(".app-dl-size").textContent = french ? size.replace(".", ",") + " Go, le " + day : size + " GB, " + day;
        });
      });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fill);
  else fill();
})();
