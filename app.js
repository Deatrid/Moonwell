(() => {
  "use strict";

  const navButtons = [...document.querySelectorAll("[data-view]")];
  const views = [...document.querySelectorAll("[data-view-panel]")];
  const toast = document.getElementById("toast");
  const toastMessage = document.getElementById("toast-message");
  const libraryGrid = document.getElementById("library-grid");
  const librarySearch = document.getElementById("library-search");
  const libraryEmpty = document.getElementById("library-empty");
  const entryDialog = document.getElementById("entry-dialog");
  let activeFilter = "all";
  let toastHandle;

  function showToast(message) {
    toastMessage.textContent = message;
    toast.hidden = false;
    window.clearTimeout(toastHandle);
    toastHandle = window.setTimeout(() => { toast.hidden = true; }, 2600);
  }

  function showView(name) {
    const target = views.find((view) => view.dataset.viewPanel === name);
    if (!target) return;

    views.forEach((view) => {
      const selected = view === target;
      view.classList.toggle("is-visible", selected);
      view.hidden = !selected;
    });

    navButtons.forEach((button) => {
      const selected = button.dataset.view === name;
      button.classList.toggle("is-active", selected);
      if (selected) button.setAttribute("aria-current", "page");
      else button.removeAttribute("aria-current");
    });

    const heading = target.querySelector("h1");
    if (heading) heading.setAttribute("tabindex", "-1");
    if (heading) heading.focus({ preventScroll: true });
  }

  navButtons.forEach((button) => button.addEventListener("click", () => showView(button.dataset.view)));
  document.querySelectorAll("[data-go]").forEach((button) => button.addEventListener("click", () => showView(button.dataset.go)));
  document.querySelector("[data-home-link]")?.addEventListener("click", (event) => {
    event.preventDefault();
    showView("overview");
  });

  function filterLibrary() {
    const query = (librarySearch?.value || "").trim().toLocaleLowerCase();
    const cards = [...libraryGrid.querySelectorAll(".library-card")];
    let visibleCount = 0;

    cards.forEach((card) => {
      const matchesFilter = activeFilter === "all" || card.dataset.category === activeFilter;
      const matchesQuery = !query || `${card.dataset.search} ${card.textContent}`.toLocaleLowerCase().includes(query);
      const visible = matchesFilter && matchesQuery;
      card.hidden = !visible;
      if (visible) visibleCount += 1;
    });

    libraryEmpty.hidden = visibleCount !== 0;
  }

  librarySearch?.addEventListener("input", filterLibrary);
  document.querySelectorAll("[data-filter]").forEach((button) => {
    button.addEventListener("click", () => {
      activeFilter = button.dataset.filter;
      document.querySelectorAll("[data-filter]").forEach((chip) => {
        const selected = chip === button;
        chip.classList.toggle("is-selected", selected);
        chip.setAttribute("aria-pressed", String(selected));
      });
      filterLibrary();
    });
  });

  function addLibraryCard(title, description, category) {
    const card = document.createElement("article");
    card.className = "library-card";
    card.dataset.category = category.toLowerCase();
    card.dataset.search = `${title} ${description}`.toLocaleLowerCase();

    const top = document.createElement("div");
    top.className = "card-top";
    const symbol = document.createElement("span");
    symbol.className = `entry-symbol ${category === "Tool" ? "symbol-clock" : "symbol-leaf"}`;
    symbol.setAttribute("aria-hidden", "true");
    symbol.textContent = category === "Tool" ? "◷" : "✳";
    const type = document.createElement("span");
    type.className = "entry-type";
    type.textContent = category.toUpperCase();
    top.append(symbol, type);

    const heading = document.createElement("h2");
    heading.textContent = title;
    const body = document.createElement("p");
    body.textContent = description || "A new entry in your collection.";
    const bottom = document.createElement("div");
    bottom.className = "card-bottom";
    const date = document.createElement("span");
    date.textContent = "Just now";
    const action = document.createElement("button");
    action.type = "button";
    action.className = "card-action";
    action.setAttribute("aria-label", `Open ${title}`);
    action.dataset.entry = title;
    action.textContent = "↗";
    bottom.append(date, action);
    card.append(top, heading, body, bottom);
    libraryGrid.prepend(card);
    filterLibrary();
  }

  document.getElementById("add-entry-button")?.addEventListener("click", () => {
    document.getElementById("quick-entry-title").value = "";
    entryDialog.showModal();
    document.getElementById("quick-entry-title").focus();
  });
  document.getElementById("cancel-entry")?.addEventListener("click", () => entryDialog.close("cancel"));
  document.getElementById("confirm-entry")?.addEventListener("click", () => {
    const titleInput = document.getElementById("quick-entry-title");
    const title = titleInput.value.trim();
    if (!title) {
      showToast("Enter a title to create the entry.");
      titleInput.focus();
      return;
    }
    addLibraryCard(title, "A new entry in your collection.", "Note");
    entryDialog.close("created");
    showView("library");
    showToast(`“${title}” was added to the library.`);
  });

  libraryGrid?.addEventListener("click", (event) => {
    const button = event.target.closest("[data-entry]");
    if (!button) return;
    const title = button.dataset.entry;
    showView("workspace");
    document.getElementById("entry-title").value = title;
    showToast(`Opened “${title}” in the workspace demo.`);
  });

  document.getElementById("entry-form")?.addEventListener("submit", (event) => {
    event.preventDefault();
    const title = document.getElementById("entry-title").value.trim();
    if (!title) {
      document.getElementById("entry-title").focus();
      return;
    }
    const description = document.getElementById("entry-description").value.trim();
    const category = document.getElementById("entry-type").value;
    addLibraryCard(title, description, category);
    showToast(`“${title}” was saved to the library.`);
    showView("library");
  });

  document.querySelectorAll("[data-toast]").forEach((button) => button.addEventListener("click", () => showToast(button.dataset.toast)));
  document.getElementById("show-toast-button")?.addEventListener("click", () => showToast("Your workspace is up to date."));

  document.getElementById("compact-toggle")?.addEventListener("change", (event) => {
    document.body.classList.toggle("is-compact", event.target.checked);
    showToast(event.target.checked ? "Compact spacing enabled." : "Standard spacing restored.");
  });
  document.getElementById("motion-toggle")?.addEventListener("change", (event) => {
    document.body.classList.toggle("reduce-motion", !event.target.checked);
    showToast(event.target.checked ? "Motion effects enabled." : "Motion effects reduced.");
  });
  document.getElementById("accent-select")?.addEventListener("change", (event) => {
    document.body.classList.remove("accent-river", "accent-clay");
    if (event.target.value !== "moss") document.body.classList.add(`accent-${event.target.value}`);
    showToast(`${event.target.options[event.target.selectedIndex].text} accent selected.`);
  });
  document.getElementById("default-view")?.addEventListener("change", (event) => {
    showView(event.target.value);
    showToast(`${event.target.options[event.target.selectedIndex].text} opened.`);
  });
  document.getElementById("confirm-toggle")?.addEventListener("change", (event) => {
    showToast(event.target.checked ? "Removal confirmations enabled." : "Removal confirmations disabled.");
  });

  entryDialog?.addEventListener("click", (event) => {
    const rect = entryDialog.getBoundingClientRect();
    const outside = event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom;
    if (outside) entryDialog.close("cancel");
  });

  // This is a visual demo: state is intentionally in-memory and resets on reload.
  showView("overview");
})();
