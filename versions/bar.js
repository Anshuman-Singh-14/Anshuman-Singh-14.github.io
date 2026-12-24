/* Shown on every archived version. Links back to the current site. */
(() => {
  const n = (location.pathname.match(/versions\/([^/]+)/) || [])[1] || "";
  const bar = document.createElement("div");
  bar.setAttribute("role", "note");
  bar.style.cssText = "position:fixed;z-index:2147483647;left:0;right:0;bottom:0;display:flex;flex-wrap:wrap;gap:4px 18px;justify-content:center;padding:11px 16px;background:#07050B;color:#E9E4F2;font:500 15px/1.4 Arial,sans-serif;box-shadow:0 -1px 0 #A45CFF";
  const text = document.createElement("span");
  text.textContent = `This is version ${n}, kept as it was. Some details are out of date.`;
  const back = document.createElement("a");
  back.href = "../../index.html";
  back.textContent = "Go to the current site";
  back.style.cssText = "color:#EBDDFF;font-weight:700;text-underline-offset:3px";
  bar.append(text, back);
  document.body.append(bar);
  document.body.style.paddingBottom = bar.offsetHeight + "px";
})();
