(function () {
  const root = document.getElementById("sarkariResultFeed");
  if (!root) return;
  const items = Array.isArray(window.SARKARIRESULT_UPDATES) ? window.SARKARIRESULT_UPDATES : [];
  if (!items.length) {
    root.innerHTML = '<p>Daily updates are being collected. Please check back soon.</p>';
    return;
  }
  const esc = value => String(value || "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  root.innerHTML = items.map(item =>
    '<article class="job-card"><h3>' + esc(item.title) + '</h3>' +
    (item.date ? '<p class="job-meta">' + esc(item.date) + '</p>' : '') +
    (item.summary ? '<p>' + esc(item.summary) + '</p>' : '') +
    '<a href="' + esc(item.url) + '" target="_blank" rel="noopener noreferrer">View update on SarkariResult ↗</a>' +
    '<p class="feed-note">Discovery listing only. Check the official department notification before applying.</p></article>'
  ).join("");
})();