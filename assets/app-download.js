// The download buttons: GitHub is asked for the latest release as the page opens, for its version and the size of each file.
// GitHub silent, the buttons still lead to the latest files.
(function () {
  function fill() {
    var boxes = document.querySelectorAll(".app-dl");
    if (!boxes.length) return;
    fetch("https://api.github.com/repos/Armongn/gaussian-splatter-docs/releases/latest", { headers: { Accept: "application/vnd.github+json" } })
      .then(function (r) { return r.ok ? r.json() : null; })
      .catch(function () { return null; })
      .then(function (release) {
        if (!release) return;
        var lang = document.documentElement.lang, french = lang === "fr", japanese = lang === "ja";
        boxes.forEach(function (box) {
          var name = box.querySelector(".app-dl-win").href.split("/").pop(), version = box.querySelector(".app-dl-version");
          var file = (release.assets || []).filter(function (a) { return a.name === name; })[0];
          if (!file) return;
          var size = (file.size / 1e9).toFixed(1), day = new Date(file.updated_at).toLocaleDateString({ fr: "fr-FR", es: "es-MX", ja: "ja-JP" }[lang] || "en-GB", { day: "numeric", month: "long", year: "numeric" });
          if (version) version.textContent = "v" + release.tag_name.replace(/^v/i, "");
          box.querySelector(".app-dl-size").textContent = french ? size.replace(".", ",") + " Go, le " + day : size + (japanese ? " GB、" : " GB, ") + day;
        });
      });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fill);
  else fill();
})();
