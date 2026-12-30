function cleanText(raw) {
  return (raw || "")
    .replace(/[\u200b\u200c\u200d\ufeff\u00ad]/g, "")
    .replace(/\u00a0/g, " ")
    .replace(/[\u201c\u201d]/g, '"')
    .replace(/[\u2018\u2019]/g, "'")
    .replace(/^\s{0,3}#{1,6}\s+/gm, "")
    .replace(/\*\*(.+?)\*\*|__(.+?)__/g, (_, a, b) => a || b || "")
    .replace(/`([^`]+)`/g, "$1")
    .replace(/\\+([`*_{}\[\]()#+\-.!~|])|\\+/g, (_, c) => c || "")
    .replace(/\s*(?:—|–|--)\s*/g, ", ")
    .replace(/[ \t]{2,}/g, " ")
    .trim();
}

const txt = document.getElementById("txt");
document.getElementById("cleanBtn").addEventListener("click", () => {
  txt.value = cleanText(txt.value);
});
document.getElementById("copyBtn").addEventListener("click", () => {
  navigator.clipboard.writeText(txt.value);
});
