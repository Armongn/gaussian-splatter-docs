// A click on a picture opens it large over the page; a click, or Esc, closes it.
(function () {
  var layer = null;

  function close() {
    if (layer) {
      layer.remove();
      layer = null;
      document.removeEventListener("keydown", onKey);
    }
  }

  function onKey(e) {
    if (e.key === "Escape") close();
  }

  function open(src, alt) {
    close();
    layer = document.createElement("div");
    layer.className = "vlm-zoom";
    var big = document.createElement("img");
    big.src = src;
    big.alt = alt || "";
    layer.appendChild(big);
    layer.addEventListener("click", close);
    document.body.appendChild(layer);
    document.addEventListener("keydown", onKey);
  }

  document.addEventListener("click", function (e) {
    var img = e.target.closest ? e.target.closest(".md-typeset img") : null;
    if (!img || img.closest(".vlm-zoom")) return;
    if ((img.naturalWidth || img.width) < 120) return;
    var link = img.closest("a");
    if (link && link.getAttribute("href") && link.getAttribute("href").split("/").pop() !== img.getAttribute("src").split("/").pop()) {
      return;
    }
    e.preventDefault();
    open(img.currentSrc || img.src, img.alt);
  });
})();
