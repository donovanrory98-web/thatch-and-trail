/* Thatch & Trail "What's on at vineyards" box. Free to use on any website.
   Paste:  <div class="tt-whats-on" data-region="West Sussex,East Sussex" data-count="5"><a href="https://thatchandtrail.com/guide/whats-on">Vineyard events from Thatch &amp; Trail</a></div>
           <script src="https://thatchandtrail.com/embed/whats-on.js" async></script> */
(function () {
  var FEED = "https://thatchandtrail.com/embed/events.json";
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]; }); }
  function render(box, data) {
    var want = (box.getAttribute("data-region") || "").split(",").map(function (r) { return r.trim().toLowerCase(); }).filter(Boolean);
    var n = parseInt(box.getAttribute("data-count") || "5", 10) || 5;
    var evs = data.events.filter(function (e) { return !want.length || want.indexOf((e.region || "").toLowerCase()) >= 0; }).slice(0, n);
    var credit = box.querySelector("a") ? box.querySelector("a").outerHTML : '<a href="https://thatchandtrail.com/guide/whats-on">Vineyard events from Thatch &amp; Trail</a>';
    var li = evs.map(function (e) {
      return '<li style="margin:0 0 8px"><strong>' + esc(e.when) + '</strong><br><a href="' + esc(e.url) + '" target="_blank" rel="noopener">' + esc(e.title) + "</a>, " + esc(e.name) + (e.town ? " (" + esc(e.town) + ")" : "") + "</li>";
    }).join("");
    box.innerHTML = '<div style="border:1px solid #d7dcd4;border-radius:8px;padding:14px 16px;font:inherit;line-height:1.45;max-width:420px">' +
      '<div style="font-weight:700;margin:0 0 10px">What\'s on at vineyards nearby</div>' +
      (li ? '<ul style="list-style:none;margin:0;padding:0">' + li + "</ul>" : "<p style=\"margin:0 0 8px\">New dates are added every week.</p>") +
      '<div style="font-size:0.85em;margin-top:6px">' + credit + "</div></div>";
  }
  function go() {
    var boxes = document.querySelectorAll(".tt-whats-on:not([data-tt-done])");
    if (!boxes.length) return;
    fetch(FEED).then(function (r) { return r.json(); }).then(function (data) {
      for (var i = 0; i < boxes.length; i++) { boxes[i].setAttribute("data-tt-done", "1"); render(boxes[i], data); }
    }).catch(function () {});
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
})();
