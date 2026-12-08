/*
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
*/
"use strict";

const translations = {
  ru: {
    documentTitle: "Moonwell — Обзор",
    skipLink: "Перейти к содержимому",
    brandLabel: "Moonwell, главная",
    navLabel: "Основная навигация",
    navCaption: "РАБОЧЕЕ ПРОСТРАНСТВО",
    navOverview: "Обзор",
    navActivity: "Активность",
    navTasks: "Задачи",
    sidebarNote: "Спокойный обзор без лишнего шума.",
    profileName: "Демонстрационный профиль",
    profileType: "Локальный пример",
    breadcrumbWorkspace: "Рабочее пространство",
    breadcrumbOverview: "Обзор",
    demoNote: "ДЕМО-ДАННЫЕ · ТОЛЬКО В ПАМЯТИ СТРАНИЦЫ",
    switchLanguage: "Переключить язык на английский",
    nextLanguage: "English",
    welcomeEyebrow: "ВАШЕ ПРОСТРАНСТВО",
    welcomeTitle: "Добрый день.",
    welcomeDescription: "Всё важное — перед вами. Продолжайте в своём темпе.",
    summaryLabel: "Сводка",
    activeTasksLabel: "Активные задачи",
    activeTasksDescription: "В текущем списке",
    completedLabel: "Завершено",
    completedDescription: "В текущем списке",
    totalTasksLabel: "Всего задач",
    totalTasksDescription: "В текущем списке",
    tasksEyebrow: "ВАШ ПЛАН",
    tasksTitle: "Текущие задачи",
    taskOne: "Продумать структуру проекта",
    taskTwo: "Подготовить материалы концепта",
    taskThree: "Проверить обратную связь",
    taskToday: "Рабочее пространство · Сегодня",
    taskDesignToday: "Дизайн · Сегодня",
    taskResearchTomorrow: "Исследование · Завтра",
    priorityImportant: "Важно",
    priorityNormal: "Обычная",
    taskInputLabel: "Название новой задачи",
    taskInputPlaceholder: "Добавить задачу…",
    addTaskButton: "Добавить",
    emptyTask: "Введите название задачи.",
    addedNow: "Добавлено сейчас",
    newPriority: "Новая",
    activityEyebrow: "ПОСЛЕДНИЕ СОБЫТИЯ",
    activityTitle: "Активность",
    activityListLabel: "Последние события",
    eventCompleted: "Задача завершена",
    eventCreated: "Создана задача",
    eventRestored: "Задача возвращена в работу",
    eventUpdated: "Рабочее пространство обновлено",
    eventPrepareNotes: "Подготовить заметки",
    eventProjectIdeas: "Идеи для нового проекта",
    eventPersonalSpace: "Личная область",
    footerConcept: "КОНЦЕПТ ОБЗОРА",
    footerVersion: "Самостоятельная демонстрация · 0.1",
    today: "Сегодня",
    yesterday: "Вчера",
    taskCountOne: "задача",
    taskCountFew: "задачи",
    taskCountMany: "задач",
    addAnnouncement: "Добавлена задача «{task}».",
    completeAnnouncement: "Задача «{task}» отмечена как выполненная.",
    restoreAnnouncement: "Задача «{task}» снова активна."
  },
  en: {
    documentTitle: "Moonwell — Overview",
    skipLink: "Skip to content",
    brandLabel: "Moonwell home",
    navLabel: "Primary navigation",
    navCaption: "WORKSPACE",
    navOverview: "Overview",
    navActivity: "Activity",
    navTasks: "Tasks",
    sidebarNote: "A calm overview, without unnecessary noise.",
    profileName: "Demo profile",
    profileType: "Local example",
    breadcrumbWorkspace: "Workspace",
    breadcrumbOverview: "Overview",
    demoNote: "DEMO DATA · STORED IN THIS PAGE ONLY",
    switchLanguage: "Switch language to Russian",
    nextLanguage: "Русский",
    welcomeEyebrow: "YOUR SPACE",
    welcomeTitle: "Good afternoon.",
    welcomeDescription: "Everything important is within view. Move at your own pace.",
    summaryLabel: "Summary",
    activeTasksLabel: "Active tasks",
    activeTasksDescription: "In the current list",
    completedLabel: "Completed",
    completedDescription: "In the current list",
    totalTasksLabel: "Total tasks",
    totalTasksDescription: "In the current list",
    tasksEyebrow: "YOUR PLAN",
    tasksTitle: "Current tasks",
    taskOne: "Plan the project structure",
    taskTwo: "Prepare concept materials",
    taskThree: "Review feedback",
    taskToday: "Workspace · Today",
    taskDesignToday: "Design · Today",
    taskResearchTomorrow: "Research · Tomorrow",
    priorityImportant: "Important",
    priorityNormal: "Normal",
    taskInputLabel: "New task name",
    taskInputPlaceholder: "Add a task…",
    addTaskButton: "Add",
    emptyTask: "Enter a task name.",
    addedNow: "Added just now",
    newPriority: "New",
    activityEyebrow: "RECENT EVENTS",
    activityTitle: "Activity",
    activityListLabel: "Recent events",
    eventCompleted: "Task completed",
    eventCreated: "Task created",
    eventRestored: "Task restored",
    eventUpdated: "Workspace updated",
    eventPrepareNotes: "Prepare notes",
    eventProjectIdeas: "Ideas for a new project",
    eventPersonalSpace: "Personal space",
    footerConcept: "OVERVIEW CONCEPT",
    footerVersion: "Standalone demonstration · 0.1",
    today: "Today",
    yesterday: "Yesterday",
    addAnnouncement: "Task “{task}” was added.",
    completeAnnouncement: "Task “{task}” was marked as complete.",
    restoreAnnouncement: "Task “{task}” is active again."
  }
};

const taskList = document.querySelector("#task-list");
const taskForm = document.querySelector("#task-form");
const taskInput = document.querySelector("#task-input");
const activeCount = document.querySelector("#active-count");
const completedCount = document.querySelector("#completed-count");
const totalCount = document.querySelector("#total-count");
const taskCount = document.querySelector("#task-count");
const activityList = document.querySelector("#activity-list");
const announcement = document.querySelector("#announcement");
const localeToggle = document.querySelector("#locale-toggle");
const currentDate = document.querySelector("#current-date");

let locale = "ru";

function currentStrings() {
  return translations[locale];
}

function localDateTime(date) {
  const year = date.getFullYear();
  const month = String(date.getMonth() + 1).padStart(2, "0");
  const day = String(date.getDate()).padStart(2, "0");
  return `${year}-${month}-${day}T${String(date.getHours()).padStart(2, "0")}:${String(date.getMinutes()).padStart(2, "0")}`;
}

function formatTaskCount(count) {
  if (locale === "en") {
    return `${count} ${count === 1 ? "task" : "tasks"}`;
  }
  const plural = new Intl.PluralRules("ru").select(count);
  const word = plural === "one"
    ? currentStrings().taskCountOne
    : plural === "few"
      ? currentStrings().taskCountFew
      : currentStrings().taskCountMany;
  return `${count} ${word}`;
}

function updateCounters() {
  const tasks = [...taskList.querySelectorAll(".task-toggle")];
  const completed = tasks.filter((task) => task.checked).length;
  const active = tasks.length - completed;
  activeCount.textContent = String(active);
  completedCount.textContent = String(completed);
  totalCount.textContent = String(tasks.length);
  taskCount.textContent = formatTaskCount(tasks.length);
}

function formatActivityTime(date) {
  const now = new Date();
  const startOfToday = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  const startOfDate = new Date(date.getFullYear(), date.getMonth(), date.getDate());
  const daysAgo = Math.round((startOfToday - startOfDate) / 86400000);
  const time = new Intl.DateTimeFormat(locale === "ru" ? "ru-RU" : "en-US", {
    hour: "2-digit",
    minute: "2-digit"
  }).format(date);

  if (daysAgo === 0) return `${currentStrings().today}, ${time}`;
  if (daysAgo === 1) return `${currentStrings().yesterday}, ${time}`;

  const dateLabel = new Intl.DateTimeFormat(locale === "ru" ? "ru-RU" : "en-US", {
    day: "numeric",
    month: "short"
  }).format(date);
  return `${dateLabel}, ${time}`;
}

function updateDateAndTimes() {
  const now = new Date();
  const dateLabel = new Intl.DateTimeFormat(locale === "ru" ? "ru-RU" : "en-US", {
    weekday: "long",
    day: "numeric",
    month: "long"
  }).format(now);
  currentDate.textContent = dateLabel;
  currentDate.dateTime = localDateTime(now);

  activityList.querySelectorAll("time").forEach((time) => {
    const timestamp = time.dataset.timestamp
      ? Number(time.dataset.timestamp)
      : now.getTime() - Number(time.dataset.minutesAgo || 0) * 60000;
    const date = new Date(timestamp);
    time.dateTime = localDateTime(date);
    time.textContent = formatActivityTime(date);
  });
}

function updateStaticTranslations() {
  const strings = currentStrings();
  document.documentElement.lang = locale === "ru" ? "ru" : "en-US";
  document.title = strings.documentTitle;

  document.querySelectorAll("[data-i18n]").forEach((element) => {
    const key = element.dataset.i18n;
    if (Object.hasOwn(strings, key)) element.textContent = strings[key];
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach((element) => {
    const key = element.dataset.i18nPlaceholder;
    if (Object.hasOwn(strings, key)) element.placeholder = strings[key];
  });
  document.querySelectorAll("[data-i18n-aria]").forEach((element) => {
    const key = element.dataset.i18nAria;
    if (Object.hasOwn(strings, key)) element.setAttribute("aria-label", strings[key]);
  });

  localeToggle.textContent = strings.nextLanguage;
  localeToggle.setAttribute("aria-label", strings.switchLanguage);

  activityList.querySelectorAll("[data-event]").forEach((item) => {
    const heading = item.querySelector("strong");
    if (heading) heading.textContent = strings[item.dataset.event];
  });
  taskList.querySelectorAll("[data-new-task-meta]").forEach((element) => {
    element.textContent = strings.addedNow;
  });
  taskList.querySelectorAll("[data-new-task-priority]").forEach((element) => {
    element.textContent = strings.newPriority;
  });
}

function announce(message) {
  announcement.textContent = "";
  announcement.textContent = message;
}

function addActivity(eventKey, taskTitle, iconName, tone) {
  const item = document.createElement("li");
  item.dataset.event = eventKey;
  item.dataset.title = taskTitle;

  const icon = document.createElement("span");
  icon.className = `activity-symbol ${tone}`;
  icon.setAttribute("aria-hidden", "true");
  const image = document.createElement("img");
  image.src = `../../assets/graphics/icons/${iconName}.svg`;
  image.width = 16;
  image.height = 16;
  image.alt = "";
  icon.append(image);

  const content = document.createElement("div");
  const heading = document.createElement("strong");
  heading.textContent = currentStrings()[eventKey];
  const description = document.createElement("p");
  description.textContent = taskTitle;
  const time = document.createElement("time");
  time.dataset.timestamp = String(Date.now());

  content.append(heading, description, time);
  item.append(icon, content);
  activityList.prepend(item);

  while (activityList.children.length > 6) {
    activityList.lastElementChild.remove();
  }
  updateDateAndTimes();
}

function syncNavigation() {
  const currentHash = window.location.hash || "#overview";
  document.querySelectorAll(".nav-link").forEach((link) => {
    if (link.hash === currentHash) {
      link.setAttribute("aria-current", "location");
    } else {
      link.removeAttribute("aria-current");
    }
  });
}

taskList.addEventListener("change", (event) => {
  if (!event.target.matches(".task-toggle")) return;

  const taskTitle = event.target.closest("li").querySelector(".task-copy strong").textContent;
  if (event.target.checked) {
    addActivity("eventCompleted", taskTitle, "check", "sage");
    announce(currentStrings().completeAnnouncement.replace("{task}", taskTitle));
  } else {
    addActivity("eventRestored", taskTitle, "tasks", "blue");
    announce(currentStrings().restoreAnnouncement.replace("{task}", taskTitle));
  }
  updateCounters();
});

taskInput.addEventListener("input", () => {
  taskInput.setCustomValidity("");
});

taskForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const title = taskInput.value.trim();
  if (!title) {
    taskInput.setCustomValidity(currentStrings().emptyTask);
    taskInput.reportValidity();
    taskInput.focus();
    return;
  }

  const item = document.createElement("li");
  const label = document.createElement("label");
  const checkbox = document.createElement("input");
  checkbox.className = "task-toggle";
  checkbox.type = "checkbox";

  const visualCheck = document.createElement("span");
  visualCheck.className = "task-check";
  visualCheck.setAttribute("aria-hidden", "true");

  const copy = document.createElement("span");
  copy.className = "task-copy";
  const strong = document.createElement("strong");
  strong.textContent = title;
  const small = document.createElement("small");
  small.dataset.newTaskMeta = "true";
  small.textContent = currentStrings().addedNow;
  copy.append(strong, small);
  label.append(checkbox, visualCheck, copy);

  const priority = document.createElement("span");
  priority.className = "priority muted";
  priority.dataset.newTaskPriority = "true";
  priority.textContent = currentStrings().newPriority;

  item.append(label, priority);
  taskList.append(item);

  taskInput.value = "";
  taskInput.setCustomValidity("");
  updateCounters();
  addActivity("eventCreated", title, "add", "sand");
  announce(currentStrings().addAnnouncement.replace("{task}", title));
  taskInput.focus();
});

localeToggle.addEventListener("click", () => {
  locale = locale === "ru" ? "en" : "ru";
  updateStaticTranslations();
  if (taskInput.validity.customError) {
    taskInput.setCustomValidity(currentStrings().emptyTask);
  }
  updateCounters();
  updateDateAndTimes();
});

window.addEventListener("hashchange", syncNavigation);

updateStaticTranslations();
updateCounters();
updateDateAndTimes();
syncNavigation();
