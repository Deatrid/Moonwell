/*
SPDX-FileCopyrightText: 2026 Deatrid
SPDX-License-Identifier: GPL-3.0-only
*/
"use strict";

const translations = {
  ru: {
    documentTitle: "Moonwell — Обзор", skipLink: "Перейти к содержимому", brandLabel: "Moonwell, главная",
    navLabel: "Основная навигация", navCaption: "РАБОЧЕЕ ПРОСТРАНСТВО", navOverview: "Обзор", navTasks: "Задачи",
    navActivity: "Активность", navSchedule: "Расписание", navNotes: "Заметки", sidebarNote: "Спокойный обзор без лишнего шума.",
    profileName: "Демонстрационный профиль", profileType: "Локальный пример", breadcrumbWorkspace: "Рабочее пространство",
    demoNote: "ДЕМО-ДАННЫЕ · ТОЛЬКО В ПАМЯТИ СТРАНИЦЫ", switchLanguage: "Переключить язык на английский", nextLanguage: "English",
    welcomeEyebrow: "ВАШЕ ПРОСТРАНСТВО", welcomeTitle: "Добрый день.", welcomeDescription: "Всё важное — перед вами. Продолжайте в своём темпе.",
    summaryLabel: "Сводка", activeTasksLabel: "Активные задачи", activeTasksDescription: "Ожидают выполнения",
    completedLabel: "Завершено", completedDescription: "В текущем списке", totalTasksLabel: "Всего задач", totalTasksDescription: "В текущем списке",
    todayFocusEyebrow: "СЛЕДУЮЩИЙ ШАГ", todayFocusTitle: "В фокусе", viewAllTasks: "Все задачи",
    nextScheduleEyebrow: "БЛИЖАЙШИЕ СОБЫТИЯ", nextScheduleTitle: "Дальше по плану", viewSchedule: "Расписание",
    recentActivityEyebrow: "ЧТО ИЗМЕНИЛОСЬ", recentActivityTitle: "Последняя активность", viewActivity: "Вся активность",
    tasksEyebrow: "ВАШ ПЛАН", tasksTitle: "Задачи", tasksDescription: "Управляйте текущими делами и отслеживайте их состояние.",
    taskListLabel: "Список задач", taskListTitle: "Все задачи", taskFiltersLabel: "Фильтр задач",
    filterAll: "Все", filterActive: "Активные", filterCompleted: "Завершённые",
    taskOne: "Продумать структуру проекта", taskTwo: "Подготовить материалы концепта", taskThree: "Проверить обратную связь",
    taskToday: "Рабочее пространство · Сегодня", taskDesignToday: "Дизайн · Сегодня", taskResearchTomorrow: "Исследование · Завтра",
    priorityHigh: "Высокий", priorityNormal: "Обычный", priorityLow: "Низкий",
    taskInputLabel: "Название новой задачи", taskInputPlaceholder: "Добавить задачу…", addTaskButton: "Добавить",
    emptyTask: "Введите название задачи.", addedNow: "Добавлено сейчас", newPriority: "Новая",
    taskCountOne: "задача", taskCountFew: "задачи", taskCountMany: "задач", noTasks: "В этом списке пока нет задач.",
    activityEyebrow: "ИСТОРИЯ РАБОТЫ", activityTitle: "Активность", activityDescription: "Хронология изменений помогает быстро восстановить ход работы.",
    activityListLabel: "Журнал событий", eventCompleted: "Задача завершена", eventCreated: "Создана задача",
    eventRestored: "Задача возвращена в работу", eventUpdated: "Рабочее пространство обновлено", eventNoteSaved: "Заметка обновлена",
    eventPrepareNotes: "Подготовить заметки", eventProjectIdeas: "Идеи для нового проекта", eventPersonalSpace: "Личная область",
    noActivity: "Событий пока нет.", scheduleEyebrow: "ВРЕМЯ И ПЛАНЫ", scheduleTitle: "Расписание",
    scheduleDescription: "Повестка показывает ближайшие события и помогает увидеть свободное время.", scheduleListLabel: "Повестка",
    scheduleFiltersLabel: "Период расписания", agendaTitle: "Повестка", scheduleAll: "Все дни", scheduleToday: "Сегодня",
    scheduleTomorrow: "Завтра", today: "Сегодня", yesterday: "Вчера", tomorrow: "Завтра", dayAfterTomorrow: "Послезавтра",
    scheduleEventOne: "Обзор материалов концепта", scheduleEventOneDetail: "Сверить заметки и рабочие файлы",
    scheduleEventTwo: "Перерыв и личные дела", scheduleEventTwoDetail: "Небольшая пауза между задачами",
    scheduleEventThree: "Проверка структуры", scheduleEventThreeDetail: "Пройтись по разделам и ссылкам",
    scheduleEventFour: "Подготовить краткий итог", scheduleEventFourDetail: "Собрать основные решения дня",
    scheduleEventFive: "Обсуждение направления", scheduleEventFiveDetail: "Сверить приоритеты на неделю",
    noSchedule: "На выбранный период событий нет.",
    notesEyebrow: "МЫСЛИ И МАТЕРИАЛЫ", notesTitle: "Заметки",
    notesDescription: "Короткие записи, которые удобно держать рядом с рабочими делами.", notesCollectionTitle: "Мои записи",
    newNoteButton: "Новая", noteEditorEyebrow: "РЕДАКТОР", noteEditorTitle: "Текст заметки", noteTitleLabel: "Название",
    noteBodyLabel: "Содержание", noteCategoryPlanning: "Планирование", noteCategoryResearch: "Исследование", noteCategoryIdeas: "Идеи",
    noteOneTitle: "Структура рабочего пространства", noteOneBody: "Обзор должен показывать главное, не перегружая первый экран. Подробные списки и история остаются в отдельных разделах.",
    noteTwoTitle: "Вопросы к материалам", noteTwoBody: "Проверить источники, уточнить спорные детали и отделить обязательные требования от идей для дальнейшей работы.",
    noteThreeTitle: "Небольшие наблюдения", noteThreeBody: "Полезная деталь должна помогать понять содержимое или действие. Если она только украшает интерфейс, её можно убрать.",
    noteSavedHint: "Изменения хранятся только в этой вкладке.", noteSavedNow: "Сохранено в памяти страницы.",
    noteTitleRequired: "Введите название заметки.", newNoteTitle: "Новая заметка", newNoteBody: "Начните с короткой мысли или списка.",
    saveNoteButton: "Сохранить", addAnnouncement: "Добавлена задача «{task}».",
    completeAnnouncement: "Задача «{task}» отмечена как выполненная.", restoreAnnouncement: "Задача «{task}» снова активна.",
    noteAnnouncement: "Заметка «{task}» сохранена.", footerConcept: "КОНЦЕПТ ОБЗОРА", footerVersion: "Самостоятельная демонстрация · 0.2"
  },
  en: {
    documentTitle: "Moonwell — Overview", skipLink: "Skip to content", brandLabel: "Moonwell home",
    navLabel: "Primary navigation", navCaption: "WORKSPACE", navOverview: "Overview", navTasks: "Tasks",
    navActivity: "Activity", navSchedule: "Schedule", navNotes: "Notes", sidebarNote: "A calm overview, without unnecessary noise.",
    profileName: "Demo profile", profileType: "Local example", breadcrumbWorkspace: "Workspace",
    demoNote: "DEMO DATA · STORED IN THIS PAGE ONLY", switchLanguage: "Switch language to Russian", nextLanguage: "Русский",
    welcomeEyebrow: "YOUR SPACE", welcomeTitle: "Good afternoon.", welcomeDescription: "Everything important is within view. Move at your own pace.",
    summaryLabel: "Summary", activeTasksLabel: "Active tasks", activeTasksDescription: "Waiting to be completed",
    completedLabel: "Completed", completedDescription: "In the current list", totalTasksLabel: "Total tasks", totalTasksDescription: "In the current list",
    todayFocusEyebrow: "NEXT STEP", todayFocusTitle: "In focus", viewAllTasks: "All tasks",
    nextScheduleEyebrow: "UPCOMING", nextScheduleTitle: "Coming up", viewSchedule: "Schedule",
    recentActivityEyebrow: "WHAT CHANGED", recentActivityTitle: "Recent activity", viewActivity: "All activity",
    tasksEyebrow: "YOUR PLAN", tasksTitle: "Tasks", tasksDescription: "Manage current work and keep track of its progress.",
    taskListLabel: "Task list", taskListTitle: "All tasks", taskFiltersLabel: "Task filter",
    filterAll: "All", filterActive: "Active", filterCompleted: "Completed",
    taskOne: "Plan the project structure", taskTwo: "Prepare concept materials", taskThree: "Review feedback",
    taskToday: "Workspace · Today", taskDesignToday: "Design · Today", taskResearchTomorrow: "Research · Tomorrow",
    priorityHigh: "High", priorityNormal: "Normal", priorityLow: "Low",
    taskInputLabel: "New task name", taskInputPlaceholder: "Add a task…", addTaskButton: "Add",
    emptyTask: "Enter a task name.", addedNow: "Added just now", newPriority: "New",
    taskCountOne: "task", taskCountFew: "tasks", taskCountMany: "tasks", noTasks: "There are no tasks in this view.",
    activityEyebrow: "WORK HISTORY", activityTitle: "Activity", activityDescription: "A chronological record makes it easier to retrace recent work.",
    activityListLabel: "Event log", eventCompleted: "Task completed", eventCreated: "Task created",
    eventRestored: "Task restored", eventUpdated: "Workspace updated", eventNoteSaved: "Note updated",
    eventPrepareNotes: "Prepare notes", eventProjectIdeas: "Ideas for a new project", eventPersonalSpace: "Personal space",
    noActivity: "There are no events yet.", scheduleEyebrow: "TIME AND PLANS", scheduleTitle: "Schedule",
    scheduleDescription: "The agenda shows upcoming events and helps reveal open time.", scheduleListLabel: "Agenda",
    scheduleFiltersLabel: "Schedule period", agendaTitle: "Agenda", scheduleAll: "All days", scheduleToday: "Today",
    scheduleTomorrow: "Tomorrow", today: "Today", yesterday: "Yesterday", tomorrow: "Tomorrow", dayAfterTomorrow: "In two days",
    scheduleEventOne: "Review concept materials", scheduleEventOneDetail: "Compare notes and working files",
    scheduleEventTwo: "Break and personal time", scheduleEventTwoDetail: "A short pause between tasks",
    scheduleEventThree: "Review the structure", scheduleEventThreeDetail: "Check sections and links",
    scheduleEventFour: "Prepare a brief summary", scheduleEventFourDetail: "Collect the day's main decisions",
    scheduleEventFive: "Direction discussion", scheduleEventFiveDetail: "Review priorities for the week",
    noSchedule: "There are no events in this period.",
    notesEyebrow: "THOUGHTS AND MATERIALS", notesTitle: "Notes",
    notesDescription: "Short records that are easy to keep beside your current work.", notesCollectionTitle: "My notes",
    newNoteButton: "New", noteEditorEyebrow: "EDITOR", noteEditorTitle: "Note editor", noteTitleLabel: "Title",
    noteBodyLabel: "Content", noteCategoryPlanning: "Planning", noteCategoryResearch: "Research", noteCategoryIdeas: "Ideas",
    noteOneTitle: "Workspace structure", noteOneBody: "The overview should show what matters without overloading the first screen. Detailed lists and history stay in their own views.",
    noteTwoTitle: "Questions about the materials", noteTwoBody: "Check sources, clarify uncertain details, and separate requirements from ideas for later work.",
    noteThreeTitle: "Small observations", noteThreeBody: "A useful detail helps explain content or an action. When it only decorates the interface, it can be removed.",
    noteSavedHint: "Changes stay in this browser tab only.", noteSavedNow: "Saved in this page's memory.",
    noteTitleRequired: "Enter a note title.", newNoteTitle: "New note", newNoteBody: "Start with a short thought or a list.",
    saveNoteButton: "Save", addAnnouncement: "Task “{task}” was added.",
    completeAnnouncement: "Task “{task}” was marked as complete.", restoreAnnouncement: "Task “{task}” is active again.",
    noteAnnouncement: "Note “{task}” was saved.", footerConcept: "OVERVIEW CONCEPT", footerVersion: "Standalone demonstration · 0.2"
  }
};

const tasks = [
  { id: 1, title: { ru: "Продумать структуру проекта", en: "Plan the project structure" }, meta: { ru: "Рабочее пространство · Сегодня", en: "Workspace · Today" }, priority: "high", done: false },
  { id: 2, title: { ru: "Подготовить материалы концепта", en: "Prepare concept materials" }, meta: { ru: "Дизайн · Сегодня", en: "Design · Today" }, priority: "normal", done: false },
  { id: 3, title: { ru: "Проверить обратную связь", en: "Review feedback" }, meta: { ru: "Исследование · Завтра", en: "Research · Tomorrow" }, priority: "normal", done: false }
];
const activityEntries = [
  { key: "eventCompleted", titleKey: "eventPrepareNotes", minutesAgo: 22, icon: "check", tone: "sage" },
  { key: "eventCreated", titleKey: "eventProjectIdeas", minutesAgo: 57, icon: "add", tone: "sand" },
  { key: "eventUpdated", titleKey: "eventPersonalSpace", minutesAgo: 1440, icon: "workspace", tone: "blue" }
];
const scheduleEntries = [
  { day: 0, time: "10:30", title: "scheduleEventOne", detail: "scheduleEventOneDetail" },
  { day: 0, time: "13:00", title: "scheduleEventTwo", detail: "scheduleEventTwoDetail" },
  { day: 1, time: "09:30", title: "scheduleEventThree", detail: "scheduleEventThreeDetail" },
  { day: 1, time: "15:00", title: "scheduleEventFour", detail: "scheduleEventFourDetail" },
  { day: 2, time: "11:00", title: "scheduleEventFive", detail: "scheduleEventFiveDetail" }
];
const notes = [
  { id: 1, category: "noteCategoryPlanning", title: { ru: "Структура рабочего пространства", en: "Workspace structure" }, body: { ru: "Обзор должен показывать главное, не перегружая первый экран. Подробные списки и история остаются в отдельных разделах.", en: "The overview should show what matters without overloading the first screen. Detailed lists and history stay in their own views." } },
  { id: 2, category: "noteCategoryResearch", title: { ru: "Вопросы к материалам", en: "Questions about the materials" }, body: { ru: "Проверить источники, уточнить спорные детали и отделить обязательные требования от идей для дальнейшей работы.", en: "Check sources, clarify uncertain details, and separate requirements from ideas for later work." } },
  { id: 3, category: "noteCategoryIdeas", title: { ru: "Небольшие наблюдения", en: "Small observations" }, body: { ru: "Полезная деталь должна помогать понять содержимое или действие. Если она только украшает интерфейс, её можно убрать.", en: "A useful detail helps explain content or an action. When it only decorates the interface, it can be removed." } }
];

const taskList = document.querySelector("#task-list");
const taskForm = document.querySelector("#task-form");
const taskInput = document.querySelector("#task-input");
const taskCount = document.querySelector("#task-count");
const activityList = document.querySelector("#activity-list");
const announcement = document.querySelector("#announcement");
const localeToggle = document.querySelector("#locale-toggle");
const currentDate = document.querySelector("#current-date");
const currentViewTitle = document.querySelector("#current-view-title");
const noteList = document.querySelector("#note-list");
const noteForm = document.querySelector("#note-form");
const noteTitleInput = document.querySelector("#note-title");
const noteBodyInput = document.querySelector("#note-body");
const noteCategory = document.querySelector("#note-category");
const noteSaveStatus = document.querySelector("#note-save-status");

let locale = "ru";
let taskFilter = "all";
let scheduleFilter = "all";
let selectedNoteId = 1;
let nextTaskId = 4;
let nextNoteId = 4;
let currentView = "overview";

function strings() { return translations[locale]; }
function el(tagName, className, text) {
  const element = document.createElement(tagName);
  if (className) element.className = className;
  if (text !== undefined && text !== null) element.textContent = text;
  return element;
}
function localDateTime(date) {
  return date.getFullYear() + "-" + String(date.getMonth() + 1).padStart(2, "0") + "-" + String(date.getDate()).padStart(2, "0") + "T" + String(date.getHours()).padStart(2, "0") + ":" + String(date.getMinutes()).padStart(2, "0");
}
function formatTaskCount(count) {
  if (locale === "en") return count + " " + (count === 1 ? "task" : "tasks");
  const plural = new Intl.PluralRules("ru").select(count);
  const word = plural === "one" ? strings().taskCountOne : plural === "few" ? strings().taskCountFew : strings().taskCountMany;
  return count + " " + word;
}
function updateCounters() {
  const completed = tasks.filter((task) => task.done).length;
  document.querySelector("#active-count").textContent = String(tasks.length - completed);
  document.querySelector("#completed-count").textContent = String(completed);
  document.querySelector("#total-count").textContent = String(tasks.length);
  taskCount.textContent = formatTaskCount(tasks.length);
}
function formatActivityTime(date) {
  const now = new Date();
  const today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  const activityDay = new Date(date.getFullYear(), date.getMonth(), date.getDate());
  const daysAgo = Math.round((today - activityDay) / 86400000);
  const time = new Intl.DateTimeFormat(locale === "ru" ? "ru-RU" : "en-US", { hour: "2-digit", minute: "2-digit" }).format(date);
  if (daysAgo === 0) return strings().today + ", " + time;
  if (daysAgo === 1) return strings().yesterday + ", " + time;
  const label = new Intl.DateTimeFormat(locale === "ru" ? "ru-RU" : "en-US", { day: "numeric", month: "short" }).format(date);
  return label + ", " + time;
}
function updateDate() {
  const now = new Date();
  currentDate.textContent = new Intl.DateTimeFormat(locale === "ru" ? "ru-RU" : "en-US", { weekday: "long", day: "numeric", month: "long" }).format(now);
  currentDate.dateTime = localDateTime(now);
}
function updateTranslations() {
  const copy = strings();
  document.documentElement.lang = locale === "ru" ? "ru" : "en-US";
  document.querySelectorAll("[data-i18n]").forEach((node) => {
    const key = node.dataset.i18n;
    if (Object.hasOwn(copy, key)) node.textContent = copy[key];
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach((node) => {
    const key = node.dataset.i18nPlaceholder;
    if (Object.hasOwn(copy, key)) node.placeholder = copy[key];
  });
  document.querySelectorAll("[data-i18n-aria]").forEach((node) => {
    const key = node.dataset.i18nAria;
    if (Object.hasOwn(copy, key)) node.setAttribute("aria-label", copy[key]);
  });
  localeToggle.textContent = copy.nextLanguage;
  localeToggle.setAttribute("aria-label", copy.switchLanguage);
  currentViewTitle.textContent = copy["nav" + currentView.charAt(0).toUpperCase() + currentView.slice(1)];
  document.title = copy.documentTitle + " — " + currentViewTitle.textContent;
}
function announce(message) {
  announcement.textContent = "";
  announcement.textContent = message;
}
function renderTaskList() {
  taskList.replaceChildren();
  const visible = tasks.filter((task) => taskFilter === "all" || (taskFilter === "active" && !task.done) || (taskFilter === "completed" && task.done));
  visible.forEach((task) => {
    const item = el("li", task.done ? "is-complete" : "");
    const label = el("label", "task-label");
    const checkbox = el("input", "task-toggle");
    checkbox.type = "checkbox";
    checkbox.checked = task.done;
    checkbox.dataset.taskId = String(task.id);
    const check = el("span", "task-check");
    check.setAttribute("aria-hidden", "true");
    const copy = el("span", "task-copy");
    copy.append(el("strong", "", task.title[locale]), el("small", "", task.meta[locale]));
    label.append(checkbox, check, copy);
    const priorityKey = "priority" + task.priority.charAt(0).toUpperCase() + task.priority.slice(1);
    item.append(label, el("span", "priority " + task.priority, strings()[priorityKey]));
    taskList.append(item);
  });
  if (!visible.length) taskList.append(el("li", "empty-state", strings().noTasks));
  document.querySelectorAll("[data-task-filter]").forEach((button) => {
    button.setAttribute("aria-pressed", String(button.dataset.taskFilter === taskFilter));
  });
}
function renderTaskPreview() {
  const list = document.querySelector("#overview-task-preview");
  list.replaceChildren();
  const preview = tasks.filter((task) => !task.done).slice(0, 3);
  if (!preview.length) {
    list.append(el("li", "empty-state", strings().noTasks));
    return;
  }
  preview.forEach((task) => {
    const item = el("li", "preview-task");
    const marker = el("span", "preview-marker " + task.priority);
    marker.setAttribute("aria-hidden", "true");
    const link = el("a", "preview-copy");
    link.href = "#tasks";
    link.append(el("strong", "", task.title[locale]), el("small", "", task.meta[locale]));
    item.append(marker, link);
    list.append(item);
  });
}
function buildActivityItem(entry) {
  const item = el("li");
  const icon = el("span", "activity-symbol " + entry.tone);
  icon.setAttribute("aria-hidden", "true");
  const image = el("img");
  image.src = "../../assets/graphics/icons/" + entry.icon + ".svg";
  image.width = 16;
  image.height = 16;
  image.alt = "";
  icon.append(image);
  const content = el("div");
  const title = entry.titleKey ? strings()[entry.titleKey] : (typeof entry.title === "string" ? entry.title : entry.title[locale]);
  const time = entry.timestamp ? new Date(entry.timestamp) : new Date(Date.now() - entry.minutesAgo * 60000);
  const timeNode = el("time", "", formatActivityTime(time));
  timeNode.dateTime = localDateTime(time);
  content.append(el("strong", "", strings()[entry.key]), el("p", "", title), timeNode);
  item.append(icon, content);
  return item;
}
function renderActivity() {
  activityList.replaceChildren();
  activityEntries.forEach((entry) => activityList.append(buildActivityItem(entry)));
  const preview = document.querySelector("#overview-activity-preview");
  preview.replaceChildren();
  activityEntries.slice(0, 2).forEach((entry) => preview.append(buildActivityItem(entry)));
  if (!activityEntries.length) {
    activityList.append(el("li", "empty-state", strings().noActivity));
    preview.append(el("li", "empty-state", strings().noActivity));
  }
}
function recordActivity(key, title, icon, tone) {
  activityEntries.unshift({ key, title, timestamp: Date.now(), icon, tone });
  if (activityEntries.length > 12) activityEntries.pop();
  renderActivity();
}
function renderSchedule() {
  const list = document.querySelector("#schedule-list");
  const preview = document.querySelector("#overview-schedule-preview");
  list.replaceChildren();
  preview.replaceChildren();
  document.querySelectorAll("[data-schedule-filter]").forEach((button) => {
    button.setAttribute("aria-pressed", String(button.dataset.scheduleFilter === scheduleFilter));
  });
  const chosen = scheduleEntries.filter((entry) => scheduleFilter === "all" || (scheduleFilter === "today" && entry.day === 0) || (scheduleFilter === "tomorrow" && entry.day === 1));
  const grouped = new Map();
  chosen.forEach((entry) => {
    if (!grouped.has(entry.day)) grouped.set(entry.day, []);
    grouped.get(entry.day).push(entry);
  });
  grouped.forEach((entries, day) => {
    const date = new Date();
    date.setDate(date.getDate() + day);
    const dayLabel = day === 0 ? strings().today : day === 1 ? strings().tomorrow : day === 2 ? strings().dayAfterTomorrow : new Intl.DateTimeFormat(locale === "ru" ? "ru-RU" : "en-US", { weekday: "long", day: "numeric", month: "short" }).format(date);
    const group = el("section", "agenda-day");
    const heading = el("h3", "", dayLabel);
    heading.append(el("time", "agenda-date", new Intl.DateTimeFormat(locale === "ru" ? "ru-RU" : "en-US", { day: "numeric", month: "short" }).format(date)));
    group.append(heading);
    entries.forEach((entry) => {
      const row = el("article", "agenda-entry");
      row.append(el("time", "agenda-time", entry.time));
      const details = el("div", "agenda-copy");
      details.append(el("strong", "", strings()[entry.title]), el("p", "", strings()[entry.detail]));
      row.append(details);
      group.append(row);
    });
    list.append(group);
  });
  if (!chosen.length) list.append(el("p", "empty-state", strings().noSchedule));
  scheduleEntries.slice(0, 2).forEach((entry) => {
    const item = el("li", "preview-event");
    item.append(el("time", "", entry.time), el("span", "", strings()[entry.title]));
    preview.append(item);
  });
}
function renderNotesList() {
  noteList.replaceChildren();
  notes.forEach((note) => {
    const item = el("li");
    const button = el("button", "note-choice" + (note.id === selectedNoteId ? " is-selected" : ""));
    button.type = "button";
    button.dataset.noteId = String(note.id);
    button.setAttribute("aria-pressed", String(note.id === selectedNoteId));
    button.append(el("strong", "", note.title[locale]), el("small", "", strings()[note.category]));
    item.append(button);
    noteList.append(item);
  });
}
function loadNote() {
  const note = notes.find((item) => item.id === selectedNoteId) || notes[0];
  if (!note) return;
  selectedNoteId = note.id;
  noteTitleInput.value = note.title[locale];
  noteBodyInput.value = note.body[locale];
  noteCategory.textContent = strings()[note.category];
  noteSaveStatus.textContent = strings().noteSavedHint;
  renderNotesList();
}
function renderAll() {
  updateCounters();
  renderTaskList();
  renderTaskPreview();
  renderActivity();
  renderSchedule();
  renderNotesList();
  updateDate();
}
function setView(viewName) {
  const views = ["overview", "tasks", "activity", "schedule", "notes"];
  currentView = views.includes(viewName) ? viewName : "overview";
  document.querySelectorAll("[data-view]").forEach((view) => {
    view.hidden = view.dataset.view !== currentView;
  });
  document.querySelectorAll(".nav-link").forEach((link) => {
    if (link.hash === "#" + currentView) link.setAttribute("aria-current", "page");
    else link.removeAttribute("aria-current");
  });
  updateTranslations();
}

taskList.addEventListener("change", (event) => {
  const checkbox = event.target.closest(".task-toggle");
  if (!checkbox) return;
  const task = tasks.find((item) => item.id === Number(checkbox.dataset.taskId));
  if (!task) return;
  task.done = checkbox.checked;
  if (task.done) {
    recordActivity("eventCompleted", task.title, "check", "sage");
    announce(strings().completeAnnouncement.replace("{task}", task.title[locale]));
  } else {
    recordActivity("eventRestored", task.title, "tasks", "blue");
    announce(strings().restoreAnnouncement.replace("{task}", task.title[locale]));
  }
  updateCounters();
  renderTaskList();
  renderTaskPreview();
});
taskInput.addEventListener("input", () => taskInput.setCustomValidity(""));
taskForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const title = taskInput.value.trim();
  if (!title) {
    taskInput.setCustomValidity(strings().emptyTask);
    taskInput.reportValidity();
    taskInput.focus();
    return;
  }
  tasks.push({
    id: nextTaskId++,
    title: { ru: title, en: title },
    meta: { ru: translations.ru.addedNow, en: translations.en.addedNow },
    priority: "normal",
    done: false
  });
  taskInput.value = "";
  taskInput.setCustomValidity("");
  taskFilter = "all";
  renderAll();
  recordActivity("eventCreated", { ru: title, en: title }, "add", "sand");
  announce(strings().addAnnouncement.replace("{task}", title));
  taskInput.focus();
});
document.querySelectorAll("[data-task-filter]").forEach((button) => {
  button.addEventListener("click", () => {
    taskFilter = button.dataset.taskFilter;
    renderTaskList();
  });
});
document.querySelectorAll("[data-schedule-filter]").forEach((button) => {
  button.addEventListener("click", () => {
    scheduleFilter = button.dataset.scheduleFilter;
    renderSchedule();
  });
});
noteList.addEventListener("click", (event) => {
  const button = event.target.closest("[data-note-id]");
  if (!button) return;
  selectedNoteId = Number(button.dataset.noteId);
  loadNote();
});
document.querySelector("#new-note").addEventListener("click", () => {
  notes.unshift({
    id: nextNoteId++,
    category: "noteCategoryIdeas",
    title: { ru: translations.ru.newNoteTitle, en: translations.en.newNoteTitle },
    body: { ru: translations.ru.newNoteBody, en: translations.en.newNoteBody }
  });
  selectedNoteId = notes[0].id;
  loadNote();
  noteTitleInput.focus();
  noteTitleInput.select();
});
noteTitleInput.addEventListener("input", () => noteTitleInput.setCustomValidity(""));
noteForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const title = noteTitleInput.value.trim();
  if (!title) {
    noteTitleInput.setCustomValidity(strings().noteTitleRequired);
    noteTitleInput.reportValidity();
    noteTitleInput.focus();
    return;
  }
  const note = notes.find((item) => item.id === selectedNoteId);
  if (!note) return;
  note.title[locale] = title;
  note.body[locale] = noteBodyInput.value;
  noteTitleInput.setCustomValidity("");
  renderNotesList();
  noteCategory.textContent = strings()[note.category];
  noteSaveStatus.textContent = strings().noteSavedNow;
  recordActivity("eventNoteSaved", note.title, "library", "blue");
  announce(strings().noteAnnouncement.replace("{task}", title));
});
localeToggle.addEventListener("click", () => {
  locale = locale === "ru" ? "en" : "ru";
  updateTranslations();
  if (taskInput.validity.customError) taskInput.setCustomValidity(strings().emptyTask);
  if (noteTitleInput.validity.customError) noteTitleInput.setCustomValidity(strings().noteTitleRequired);
  renderAll();
  loadNote();
  setView(currentView);
});
window.addEventListener("hashchange", () => {
  setView(window.location.hash.slice(1));
  window.scrollTo(0, 0);
});

updateTranslations();
renderAll();
loadNote();
setView(window.location.hash.slice(1) || "overview");
