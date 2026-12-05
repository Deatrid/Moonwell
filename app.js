/* SPDX-License-Identifier: GPL-3.0-or-later */
/* Copyright (C) 2026 Deatrid */
/* Modified by Deatrid on 2026-12-05 */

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
  const languageSelect = document.getElementById("language-select");
  let activeFilter = "all";
  let activeLocale = "ru";
  let toastHandle;

  const originalHTML = new WeakMap();
  const originalAttributes = new WeakMap();

  const ruHTML = [
    [".skip-link", "Перейти к содержимому"],
    [".topbar-meta > span:nth-child(2)", "Демо концептов"],
    [".version-label", "0.1 · КОНЦЕПТ"],
    [".sidebar-heading", "КОНЦЕПТЫ"],
    [".nav-item[data-view='overview'] > span:nth-child(2)", "Обзор"],
    [".nav-item[data-view='settings'] > span:nth-child(2)", "Настройки"],
    [".nav-item[data-view='library'] > span:nth-child(2)", "Библиотека"],
    [".nav-item[data-view='workspace'] > span:nth-child(2)", "Рабочая область"],
    [".nav-item[data-view='dialogs'] > span:nth-child(2)", "Диалоги"],
    [".sidebar-note p", "Спокойная структура.<br>Ясная цель."],
    ["#view-overview .eyebrow", "КОНЦЕПТ 01 <span>·</span> ОБЗОР"],
    ["#page-title-overview", "Всё важное — перед глазами."],
    ["#view-overview .page-description", "Компактная панель состояния, недавних событий и следующего полезного действия."],
    ["#view-overview .welcome-panel .panel-kicker", "ВАША РАБОЧАЯ ОБЛАСТЬ"],
    ["#view-overview .welcome-panel h2", "Рады вас видеть."],
    ["#view-overview .welcome-panel p", "Держите главное под рукой, а всё остальное — в стороне."],
    ["#view-overview .welcome-panel .button", "Открыть библиотеку <span aria-hidden='true'>→</span>"],
    ["#view-overview .metric-panel .panel-label", "СОХРАНЁННЫЕ ЗАПИСИ"],
    ["#view-overview .metric-caption", "В 3 коллекциях"],
    ["#view-overview .meter-caption > span", "Место в коллекции"],
    ["#view-overview .activity-panel .panel-label", "НЕДАВНИЕ СОБЫТИЯ"],
    ["#view-overview .activity-panel h2", "Последние заметки"],
    [".activity-copy strong", ["Заметки рабочей области", "Северная тропа", "Спокойные настройки"]],
    [".activity-copy small", ["Коллекция обновлена", "Добавлена новая запись", "Параметры изменены"]],
    ["#view-overview .activity-list time", ["Сегодня", "Вчера", "2 дня назад"]],
    ["#view-overview .text-button", "Посмотреть все записи <span aria-hidden='true'>→</span>"],
    ["#view-overview .next-number", "СЛЕДУЮЩИЙ ШАГ"],
    ["#view-overview .next-content h2", "Добавьте короткую заметку."],
    ["#view-overview .next-content p", "Сохраните полезную мысль, пока она свежа."],
    ["#view-overview .next-panel .button", "Открыть рабочую область"],
    ["#view-settings .eyebrow", "КОНЦЕПТ 02 <span>·</span> ПАРАМЕТРЫ"],
    ["#page-title-settings", "Настройте под себя."],
    ["#view-settings .page-description", "Понятные подписи, короткие пояснения и привычные элементы управления."],
    ["#view-settings .settings-panel .panel-label", ["ОТОБРАЖЕНИЕ", "ПОВЕДЕНИЕ"]],
    ["#view-settings .settings-panel h2", ["Внешний вид", "Рабочая область"]],
    ["#view-settings .setting-copy strong", ["Компактные интервалы", "Эффекты движения", "Подтверждать удаление", "Переход к разделу"]],
    ["#view-settings .setting-copy p", ["Уменьшить расстояние между элементами интерфейса.", "Использовать короткие переходы при навигации и показе обратной связи.", "Спрашивать подтверждение перед окончательным удалением записи.", "Открыть другой раздел демонстрации концептов."]],
    ["#view-settings .settings-footnote span:last-child", "Настройки в этой демонстрации временные и сбрасываются при перезагрузке страницы."],
    ["#view-settings .switch .sr-only", ["Компактные интервалы", "Эффекты движения", "Подтверждать удаление"]],
    ["#accent-select option", ["Мшистый", "Речной", "Глиняный"]],
    ["#default-view option", ["Обзор", "Библиотека", "Рабочая область"]],
    ["#view-library .eyebrow", "КОНЦЕПТ 03 <span>·</span> КОЛЛЕКЦИЯ"],
    ["#page-title-library", "Место для полезного."],
    ["#view-library .page-description", "Простая коллекция с поиском, фильтрами и понятными действиями."],
    [".filter-chip[data-filter='all']", "Все <span>4</span>"],
    [".filter-chip[data-filter='notes']", "Заметки"],
    [".filter-chip[data-filter='tools']", "Инструменты"],
    ["#view-library .add-button", "<span aria-hidden='true'>＋</span> Новая запись"],
    ["#view-library .library-card:not([data-dynamic='true']) h2", ["Северная тропа", "Таймер фокуса", "Заметки о цвете", "Чек-лист выпуска"]],
    ["#view-library .library-card:not([data-dynamic='true']) > p", ["Короткая полевая заметка о тихом маршруте за старым мостом.", "Небольшой режим работы, который помогает сосредоточиться на одной задаче.", "Сдержанная палитра природных оттенков для спокойной рабочей области.", "Короткая повторяемая проверка перед публикацией новой сборки."]],
    ["#view-library .library-card:not([data-dynamic='true']) .entry-type", ["ЗАМЕТКА", "ИНСТРУМЕНТ", "ЗАМЕТКА", "ИНСТРУМЕНТ"]],
    ["#view-library .library-card:not([data-dynamic='true']) .card-bottom > span", ["Обновлено сегодня", "Обновлено вчера", "Обновлено 2 дек.", "Обновлено 28 ноя."]],
    ["#library-empty", "По этому запросу ничего не найдено. Попробуйте изменить запрос или снять фильтр."],
    ["#view-workspace .eyebrow", "КОНЦЕПТ 04 <span>·</span> РЕДАКТОР"],
    ["#page-title-workspace", "Спокойное место для работы."],
    ["#view-workspace .page-description", "Сосредоточенная форма помогает выполнить небольшую задачу без лишних шагов."],
    ["#view-workspace .panel-label", ["НОВАЯ ЗАПИСЬ", "НЕБОЛЬШОЕ НАПОМИНАНИЕ"]],
    ["#view-workspace #entry-form h2", "Детали записи"],
    ["#view-workspace .draft-label", "ЧЕРНОВИК"],
    ["label[for='entry-title']", "Название <span>Обязательно</span>"],
    ["label[for='entry-type']", "Тип"],
    ["label[for='entry-description']", "Описание"],
    ["#entry-type option", ["Заметка", "Инструмент"]],
    ["#view-workspace .form-hint", "Пишите кратко. Позже запись можно изменить."],
    ["#view-workspace #entry-form button[type='submit']", "Сохранить запись <span aria-hidden='true'>→</span>"],
    ["#view-workspace .guidance-panel h2", "По одной задаче за раз."],
    ["#view-workspace .guidance-panel p", "Хорошая форма запрашивает только то, что нужно сейчас. Необязательные поля должны оставаться необязательными."],
    ["#view-workspace .guidance-foot", "MOONWELL / ПАТТЕРН 04"],
    ["#view-dialogs .eyebrow", "КОНЦЕПТ 05 <span>·</span> ОБРАТНАЯ СВЯЗЬ"],
    ["#page-title-dialogs", "Действия должны быть понятны."],
    ["#view-dialogs .page-description", "Диалог объясняет последствия, предлагает безопасный выход и подсказывает следующий шаг."],
    ["#view-dialogs .panel-label", ["ПОДТВЕРЖДЕНИЕ ДЕЙСТВИЯ", "МГНОВЕННАЯ ОБРАТНАЯ СВЯЗЬ"]],
    ["#view-dialogs .sample-dialog h2", "Удалить эту запись?"],
    ["#view-dialogs .sample-dialog p", "Запись будет удалена из коллекции. Можно отменить действие и оставить всё как есть."],
    ["#view-dialogs .sample-dialog .button-secondary", "Отмена"],
    ["#view-dialogs .sample-dialog .button-danger", "Удалить запись"],
    ["#view-dialogs .feedback-panel h2", "Попробуйте уведомление."],
    ["#view-dialogs .feedback-panel p", "Сообщения об успехе и состоянии должны быть короткими, конкретными и не мешать работе."],
    ["#show-toast-button", "Показать уведомление"],
    ["#view-dialogs .inline-example strong", "Изменения сохранены"],
    ["#view-dialogs .inline-example small", "Настройки обновлены."],
    [".main-footer span:nth-child(2)", "Небольшие паттерны. Понятная цель."],
    ["#footer-legal", "© 2026 Deatrid · GPL-3.0-or-later · Без гарантий · Распространение по лицензии · <a href=\"LICENSE\">Лицензия</a>"],
    [".main-footer span:nth-child(4)", "НЕЗАВИСИМАЯ КОНЦЕПЦИЯ"],
    [".entry-dialog .eyebrow", "НОВАЯ ЗАПИСЬ В КОЛЛЕКЦИИ"],
    ["#dialog-title", "Добавить запись."],
    [".entry-dialog .dialog-description", "Дайте записи короткое название. Подробности можно добавить позже."],
    [".entry-dialog .field-label", "Название <span>Обязательно</span>"],
    ["#cancel-entry", "Отмена"],
    ["#confirm-entry", "Создать запись"],
    ["#toast-message", "Сохранено."]
  ];

  const ruAttributes = [
    [".brand", "aria-label", "Moonwell — на главную"],
    [".sidebar", "aria-label", "Навигация по концептам"],
    ["#language-select", "aria-label", "Язык интерфейса"],
    ["#accent-select", "aria-label", "Цвет акцента"],
    ["#library-search", "placeholder", "Поиск записей…"],
    [".search-field .sr-only", "textContent", "Поиск записей"],
    [".filter-group", "aria-label", "Фильтр записей"],
    ["#entry-title", "placeholder", "Введите название записи"],
    ["#entry-description", "placeholder", "Краткое описание (необязательно)"],
    ["#quick-entry-title", "placeholder", "Название записи"],
    [".entry-dialog .icon-button", "aria-label", "Закрыть диалог"]
  ];

  const messages = {
    ru: {
      enterTitle: "Введите название записи.",
      newEntryDescription: "Новая запись в вашей коллекции.",
      justNow: "Только что",
      openEntry: (title) => "Открыть запись «" + title + "»",
      addedEntry: (title) => "«" + title + "» добавлена в библиотеку.",
      openedEntry: (title) => "Запись «" + title + "» открыта в демонстрации рабочей области.",
      savedEntry: (title) => "Запись «" + title + "» сохранена в библиотеке.",
      workspaceUpdated: "Рабочая область обновлена.",
      compactOn: "Компактные интервалы включены.",
      compactOff: "Стандартные интервалы восстановлены.",
      motionOn: "Эффекты движения включены.",
      motionOff: "Эффекты движения уменьшены.",
      confirmOn: "Подтверждение удаления включено.",
      confirmOff: "Подтверждение удаления отключено.",
      nothingChanged: "Изменения не внесены.",
      removeDemo: "Это демонстрация. Запись не удалена."
    },
    "en-US": {
      enterTitle: "Enter a title to create the entry.",
      newEntryDescription: "A new entry in your collection.",
      justNow: "Just now",
      openEntry: (title) => "Open " + title,
      addedEntry: (title) => "“" + title + "” was added to the library.",
      openedEntry: (title) => "Opened “" + title + "” in the workspace demo.",
      savedEntry: (title) => "“" + title + "” was saved to the library.",
      workspaceUpdated: "Your workspace is up to date.",
      compactOn: "Compact spacing enabled.",
      compactOff: "Standard spacing restored.",
      motionOn: "Motion effects enabled.",
      motionOff: "Motion effects reduced.",
      confirmOn: "Removal confirmations enabled.",
      confirmOff: "Removal confirmations disabled.",
      nothingChanged: "Nothing was changed.",
      removeDemo: "This is a demo. No entry was removed."
    }
  };

  function localizeHTML(selector, russianValues) {
    document.querySelectorAll(selector).forEach((element, index) => {
      if (!originalHTML.has(element)) originalHTML.set(element, element.innerHTML);
      if (activeLocale === "ru") {
        const value = Array.isArray(russianValues) ? russianValues[index] : russianValues;
        if (value !== undefined) element.innerHTML = value;
      } else {
        element.innerHTML = originalHTML.get(element);
      }
    });
  }

  function localizeAttribute(selector, attribute, russianValue) {
    document.querySelectorAll(selector).forEach((element) => {
      let saved = originalAttributes.get(element);
      if (!saved) {
        saved = {};
        originalAttributes.set(element, saved);
      }
      if (!(attribute in saved)) saved[attribute] = attribute === "textContent" ? element.textContent : element.getAttribute(attribute);
      if (activeLocale === "ru") {
        if (attribute === "textContent") element.textContent = russianValue;
        else element.setAttribute(attribute, russianValue);
      } else {
        const original = saved[attribute];
        if (attribute === "textContent") element.textContent = original;
        else if (original === null) element.removeAttribute(attribute);
        else element.setAttribute(attribute, original);
      }
    });
  }

  function applyLocale(locale) {
    activeLocale = locale === "en-US" ? "en-US" : "ru";
    document.documentElement.lang = activeLocale;
    document.title = activeLocale === "ru" ? "Moonwell — концепты интерфейсов" : "Moonwell — UI concepts";
    const description = document.querySelector('meta[name="description"]');
    if (description) description.content = activeLocale === "ru"
      ? "Moonwell — небольшая коллекция практичных и лаконичных концептов интерфейсов."
      : "Moonwell — a small collection of practical, restrained UI concepts.";

    ruHTML.forEach(([selector, values]) => localizeHTML(selector, values));
    ruAttributes.forEach(([selector, attribute, value]) => localizeAttribute(selector, attribute, value));

    const languageLabel = document.getElementById("language-label");
    if (languageLabel) languageLabel.textContent = activeLocale === "ru" ? "Язык интерфейса" : "Interface language";
    if (languageSelect) languageSelect.value = activeLocale;

    document.querySelectorAll(".library-card").forEach((card) => {
      const category = card.dataset.category;
      const type = card.querySelector(".entry-type");
      const action = card.querySelector(".card-action");
      if (card.dataset.dynamic === "true") {
        if (type) type.textContent = activeLocale === "ru"
          ? (category === "tools" ? "ИНСТРУМЕНТ" : "ЗАМЕТКА")
          : (category === "tools" ? "TOOL" : "NOTE");
        if (card.dataset.defaultDescription === "true") {
          const body = card.querySelector("p");
          if (body) body.textContent = messages[activeLocale].newEntryDescription;
        }
        const date = card.querySelector(".card-bottom > span");
        if (date) date.textContent = messages[activeLocale].justNow;
      }
      if (action) {
        const title = card.querySelector("h2")?.textContent || action.dataset.entry || "";
        action.setAttribute("aria-label", messages[activeLocale].openEntry(title));
      }
    });
    filterLibrary();
  }

  try {
    if (window.localStorage.getItem("moonwell.locale") === "en-US") activeLocale = "en-US";
  } catch (_) {
    // The demo remains usable when browser storage is unavailable.
  }
  languageSelect?.addEventListener("change", () => {
    applyLocale(languageSelect.value);
    try { window.localStorage.setItem("moonwell.locale", activeLocale); } catch (_) { /* Ignore storage errors. */ }
  });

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
    if (heading) {
      heading.setAttribute("tabindex", "-1");
      heading.focus({ preventScroll: true });
    }
  }

  function filterLibrary() {
    const query = (librarySearch?.value || "").trim().toLocaleLowerCase();
    const cards = [...libraryGrid.querySelectorAll(".library-card")];
    let visibleCount = 0;
    cards.forEach((card) => {
      const matchesFilter = activeFilter === "all" || card.dataset.category === activeFilter;
      const matchesQuery = !query || (card.dataset.search + " " + card.textContent).toLocaleLowerCase().includes(query);
      const visible = matchesFilter && matchesQuery;
      card.hidden = !visible;
      if (visible) visibleCount += 1;
    });
    libraryEmpty.hidden = visibleCount !== 0;
  }

  function addLibraryCard(title, description, category) {
    const normalizedCategory = category === "Tool" ? "tools" : "notes";
    const card = document.createElement("article");
    card.className = "library-card";
    card.dataset.category = normalizedCategory;
    card.dataset.dynamic = "true";
    card.dataset.search = (title + " " + description).toLocaleLowerCase();

    const top = document.createElement("div");
    top.className = "card-top";
    const symbol = document.createElement("span");
    symbol.className = "entry-symbol " + (normalizedCategory === "tools" ? "symbol-clock" : "symbol-leaf");
    symbol.setAttribute("aria-hidden", "true");
    symbol.textContent = normalizedCategory === "tools" ? "◷" : "✳";
    const type = document.createElement("span");
    type.className = "entry-type";
    type.textContent = activeLocale === "ru"
      ? (normalizedCategory === "tools" ? "ИНСТРУМЕНТ" : "ЗАМЕТКА")
      : (normalizedCategory === "tools" ? "TOOL" : "NOTE");
    top.append(symbol, type);

    const heading = document.createElement("h2");
    heading.textContent = title;
    const body = document.createElement("p");
    if (!description || description === messages[activeLocale].newEntryDescription) card.dataset.defaultDescription = "true";
    body.textContent = description || messages[activeLocale].newEntryDescription;
    const bottom = document.createElement("div");
    bottom.className = "card-bottom";
    const date = document.createElement("span");
    date.textContent = messages[activeLocale].justNow;
    const action = document.createElement("button");
    action.type = "button";
    action.className = "card-action";
    action.setAttribute("aria-label", messages[activeLocale].openEntry(title));
    action.dataset.entry = title;
    action.textContent = "↗";
    bottom.append(date, action);
    card.append(top, heading, body, bottom);
    libraryGrid.prepend(card);
    filterLibrary();
  }

  navButtons.forEach((button) => button.addEventListener("click", () => showView(button.dataset.view)));
  document.querySelectorAll("[data-go]").forEach((button) => button.addEventListener("click", () => showView(button.dataset.go)));
  document.querySelector("[data-home-link]")?.addEventListener("click", (event) => {
    event.preventDefault();
    showView("overview");
  });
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
      showToast(messages[activeLocale].enterTitle);
      titleInput.focus();
      return;
    }
    addLibraryCard(title, messages[activeLocale].newEntryDescription, "Note");
    entryDialog.close("created");
    showView("library");
    showToast(messages[activeLocale].addedEntry(title));
  });

  libraryGrid?.addEventListener("click", (event) => {
    const button = event.target.closest("[data-entry]");
    if (!button) return;
    const title = button.closest(".library-card")?.querySelector("h2")?.textContent || button.dataset.entry;
    showView("workspace");
    document.getElementById("entry-title").value = title;
    showToast(messages[activeLocale].openedEntry(title));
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
    showToast(messages[activeLocale].savedEntry(title));
    showView("library");
  });

  document.querySelectorAll("[data-toast]").forEach((button) => {
    button.addEventListener("click", () => {
      showToast(button.dataset.toast === "cancel"
        ? messages[activeLocale].nothingChanged
        : messages[activeLocale].removeDemo);
    });
  });
  document.getElementById("show-toast-button")?.addEventListener("click", () => showToast(messages[activeLocale].workspaceUpdated));

  document.getElementById("compact-toggle")?.addEventListener("change", (event) => {
    document.body.classList.toggle("is-compact", event.target.checked);
    showToast(event.target.checked ? messages[activeLocale].compactOn : messages[activeLocale].compactOff);
  });
  document.getElementById("motion-toggle")?.addEventListener("change", (event) => {
    document.body.classList.toggle("reduce-motion", !event.target.checked);
    showToast(event.target.checked ? messages[activeLocale].motionOn : messages[activeLocale].motionOff);
  });
  document.getElementById("accent-select")?.addEventListener("change", (event) => {
    document.body.classList.remove("accent-river", "accent-clay");
    if (event.target.value !== "moss") document.body.classList.add("accent-" + event.target.value);
    const selectedText = event.target.options[event.target.selectedIndex].text;
    showToast(activeLocale === "ru" ? "Выбран акцент: " + selectedText + "." : selectedText + " accent selected.");
  });
  document.getElementById("default-view")?.addEventListener("change", (event) => {
    showView(event.target.value);
    const selectedText = event.target.options[event.target.selectedIndex].text;
    showToast(activeLocale === "ru" ? "Открыт раздел: " + selectedText + "." : selectedText + " opened.");
  });
  document.getElementById("confirm-toggle")?.addEventListener("change", (event) => {
    showToast(event.target.checked ? messages[activeLocale].confirmOn : messages[activeLocale].confirmOff);
  });

  entryDialog?.addEventListener("click", (event) => {
    const rect = entryDialog.getBoundingClientRect();
    const outside = event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom;
    if (outside) entryDialog.close("cancel");
  });

  applyLocale(activeLocale);
  showView("overview");
})();
