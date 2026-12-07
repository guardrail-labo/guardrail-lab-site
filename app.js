const selector = document.querySelector(".layer-selector");
const tabs = Array.from(selector.querySelectorAll(".layer-tab"));
const panels = tabs.map((tab) => document.querySelector(tab.getAttribute("href")));

function selectLayer(index, focus = false) {
  tabs.forEach((tab, tabIndex) => {
    const selected = index === tabIndex;
    tab.setAttribute("aria-selected", String(selected));
    tab.tabIndex = selected ? 0 : -1;
    panels[tabIndex].hidden = !selected;
  });

  if (focus) tabs[index].focus();
}

selector.setAttribute("role", "tablist");
tabs.forEach((tab, index) => {
  const panel = panels[index];
  tab.id = `layer-tab-${index + 1}`;
  tab.setAttribute("role", "tab");
  tab.setAttribute("aria-controls", panel.id);
  panel.setAttribute("role", "tabpanel");
  panel.setAttribute("aria-labelledby", tab.id);
  panel.tabIndex = 0;

  tab.addEventListener("click", (event) => {
    event.preventDefault();
    selectLayer(index);
  });

  tab.addEventListener("keydown", (event) => {
    const directions = {
      ArrowDown: (index + 1) % tabs.length,
      ArrowRight: (index + 1) % tabs.length,
      ArrowUp: (index + tabs.length - 1) % tabs.length,
      ArrowLeft: (index + tabs.length - 1) % tabs.length,
      Home: 0,
      End: tabs.length - 1,
    };
    if (!Object.hasOwn(directions, event.key)) return;
    event.preventDefault();
    selectLayer(directions[event.key], true);
  });
});

function selectFromLocation() {
  const linkedPanel = panels.findIndex((panel) => `#${panel.id}` === window.location.hash);
  if (linkedPanel >= 0) selectLayer(linkedPanel);
}

selectLayer(2);
selectFromLocation();
window.addEventListener("hashchange", selectFromLocation);

const promptField = document.querySelector("#ai-prompt");
const copyButton = document.querySelector(".prompt-copy");
const copyStatus = document.querySelector(".prompt-status");

copyButton.hidden = false;
copyButton.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(promptField.value);
    copyStatus.textContent = "依頼文をコピーしました。";
  } catch {
    promptField.focus();
    promptField.select();
    copyStatus.textContent = "依頼文を選択しました。端末のコピー操作でコピーしてください。";
  }
});
